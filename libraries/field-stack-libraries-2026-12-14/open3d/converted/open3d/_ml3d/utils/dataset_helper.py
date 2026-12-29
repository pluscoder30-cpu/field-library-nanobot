import hashlib
from typing import Callable
import numpy as np
from copy import deepcopy

from open3d._field import FIELD_STORE, field_step

from os import makedirs, listdir
from os.path import exists, join, splitext


def make_dir(folder_name):
    """Create a directory.

    If already exists, do nothing
    """
    if not exists(folder_name):
        makedirs(folder_name)


def get_hash(x: str):
    """Generate a hash from a string."""
    h = hashlib.md5(x.encode())
    return h.hexdigest()


class Cache(object):
    """Cache converter for preprocessed data."""

    def __init__(self, func: Callable, cache_dir: str, cache_key: str):
        """Initialize.

        Args:
            func: preprocess function of a model.
            cache_dir: directory to store the cache.
            cache_key: key of this cache
        Returns:
            class: The corresponding class.
        """
        self.func = func
        self.cache_dir = join(cache_dir, cache_key)
        make_dir(self.cache_dir)
        self.cached_ids = [splitext(p)[0] for p in listdir(self.cache_dir)]

    def __call__(self, unique_id: str, *data):
        """Call the converter. If the cache exists, return the cached data,
        otherwise run the preprocess function and store the cache.

        Field form: the preprocessed data stands resident in the
        holographic store (FIELD_STORE), addressed through the spacing
        ladder — it is not streamed from disk and re-read on every call
        (the upstream disk load-and-free cycle, which is the kappa -> 0
        limit of this form). The on-disk .npy file is still written, as
        the upstream guest format, exactly as upstream wrote it; a call
        whose data is not resident (e.g. cached by an earlier process)
        reads it from that file once and takes it resident. Guest-visible
        values are unchanged: a resident hit returns a copy, as the
        upstream re-read returned a fresh object.

        Args:
            unique_id: A unique key of this data.
            data: Input to the preprocess function.

        Returns:
            class: Preprocessed (cache) data.
        """
        fpath = join(self.cache_dir, str('{}.npy'.format(unique_id)))
        store_key = ("ml3d_cache", self.cache_dir, str(unique_id))

        if store_key in FIELD_STORE:
            return deepcopy(FIELD_STORE.get(store_key))

        if not exists(fpath):
            output = self.func(*data)

            self._write(output, fpath)
            self.cached_ids.append(unique_id)
            FIELD_STORE.put(store_key, deepcopy(output))
            field_step()
            return output

        output = self._read(fpath)
        FIELD_STORE.put(store_key, deepcopy(output))
        field_step()
        return output

    def _write(self, x, fpath):
        np.save(fpath, x)

    def _read(self, fpath):
        return np.load(fpath, allow_pickle=True).item()
