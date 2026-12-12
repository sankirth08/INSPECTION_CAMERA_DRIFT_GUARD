import numpy as np

from src.drift_detector import score_embeddings


def test_score_embeddings_returns_scores():
    reference_embeddings = np.array([
        [0.0, 0.0],
        [10.0, 10.0]
    ])

    query_embeddings = np.array([
        [1.0, 0.0],
        [9.0, 10.0]
    ])

    scores = score_embeddings(
        reference_embeddings,
        query_embeddings
    )

    assert len(scores) == 2
    assert np.all(scores >= 0)


def test_score_embeddings_nearest_distance():
    reference_embeddings = np.array([
        [0.0, 0.0],
        [10.0, 10.0]
    ])

    query_embeddings = np.array([
        [3.0, 4.0]
    ])

    scores = score_embeddings(
        reference_embeddings,
        query_embeddings
    )

    assert np.isclose(scores[0], 5.0)


def test_far_embeddings_have_higher_scores():
    reference_embeddings = np.array([
        [0.0, 0.0],
        [1.0, 1.0]
    ])

    query_embeddings = np.array([
        [0.5, 0.5],
        [20.0, 20.0]
    ])

    scores = score_embeddings(
        reference_embeddings,
        query_embeddings
    )

    assert scores[1] > scores[0]


def test_one_dimensional_embeddings_are_treated_as_single_vectors():
    scores = score_embeddings(
        np.array([0.0, 0.0]),
        np.array([3.0, 4.0])
    )

    assert np.isclose(scores[0], 5.0)


def test_empty_embedding_arrays_are_rejected():
    with np.testing.assert_raises(ValueError):
        score_embeddings(
            np.empty((0, 2)),
            np.array([[0.0, 0.0]])
        )


def test_non_finite_embeddings_are_rejected():
    with np.testing.assert_raises(ValueError):
        score_embeddings(
            np.array([[0.0, np.nan]]),
            np.array([[0.0, 0.0]])
        )