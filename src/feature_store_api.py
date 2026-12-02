from typing import Optional
import hsfs
import hopsworks

import src.config as config

def get_feature_store() -> hsfs.feature_store.FeatureStore:
    """
    connects to hopsworks and returns a pointer to feature store
    """
    project= hopsworks.login(
        project= config.HOPSWORKS_PROJECT_NAME,
        api_value_key= config.HOPSWORKS_API_KEY
    )

    return project.get_feature_store()

def get_feature_group(
    name: str, version: Optional[int]= 1) -> hsfs.feature_group.FeatureGroup:
    """
    connects to the feature store and returns a pointer to the
    given feature group "name"
    """
    return get_feature_store().get_feature_group(
        name= name,
        version= version
    )