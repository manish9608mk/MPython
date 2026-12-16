"""NumPy memory layout and reliable numerical computation.

An ndarray has a data buffer, dtype, shape and byte strides. Basic
slicing normally gives a view; advanced indexing gives a copy. reshape
may do either. A transpose often changes strides without copying.
Contiguity affects some native operations; a copy is not always faster.
Fixed-width integer arithmetic can overflow. Floating point is approximate.
Solve linear systems instead of explicitly computing an inverse.
"""
import numpy as np

def main():
    original = np.arange(12, dtype=np.int64).reshape(3,4)
    view = original[:, 1:3]
    selected = original[:, [1,2]]
    assert np.shares_memory(original, view)
    assert not np.shares_memory(original, selected)
    view[0,0] = 99
    assert original[0,1] == 99 and selected[0,0] == 1
    transposed = original.T
    assert transposed.strides == original.strides[::-1]
    assert np.shares_memory(original, transposed)
    contiguous = np.ascontiguousarray(transposed)
    assert contiguous.flags.c_contiguous
    assert np.array_equal(contiguous, transposed)
    assert original.nbytes == original.size * original.itemsize

    narrow = np.array([120], dtype=np.int8)
    # Widen before addition rather than after overflow.
    assert (narrow.astype(np.int64) + 20).item() == 140
    assert np.isclose(0.1 + 0.2, 0.3)
    values = np.array([1.0, np.nan, 3.0])
    assert np.isfinite(values).sum() == 2
    assert np.nanmean(values) == 2.0

    a = np.array([[3.,1.],[1.,2.]])
    target = np.array([9.,8.])
    solution = np.linalg.solve(a,target)
    np.testing.assert_allclose(a @ solution,target)
    # Least squares: minimize squared residuals for a rectangular system.
    x = np.column_stack([np.ones(4), np.arange(4)])
    coef, _, rank, _ = np.linalg.lstsq(x, np.array([2.,5.,8.,11.]),rcond=None)
    assert rank == 2
    np.testing.assert_allclose(coef,[2.,3.])
    rng1,rng2 = np.random.default_rng(42),np.random.default_rng(42)
    np.testing.assert_array_equal(rng1.integers(0,100,5),rng2.integers(0,100,5))
    print("NumPy memory, stability and linear algebra checks passed")

if __name__ == "__main__":
    main()
