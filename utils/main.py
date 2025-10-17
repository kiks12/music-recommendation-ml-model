""" Utility module """

import pandas


features = ['energy', 'tempo', 'danceability', 'loudness',
            'liveness', 'valence', 'instrumentalness', 'acousticness']


def get_features(dataframe: pandas.DataFrame) -> pandas.DataFrame:
    """
    Use the following audio features:
    - energy
    - tempo
    - danceability
    - loudness
    - liveness
    - valence
    - instrumentalness
    - acousticness

    @param dataframe - the dataframe from spotify dataset
    """
    extracted_features = dataframe[features]
    return extracted_features
