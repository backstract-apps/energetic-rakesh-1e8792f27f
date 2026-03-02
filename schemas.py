from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    target_calories: Optional[Union[int, float]]=None
    current_weight: Optional[float]=None
    activity_level: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    target_calories: Optional[Union[int, float]]=None
    current_weight: Optional[float]=None
    activity_level: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    name: Optional[str]=None
    calories_per_100g: Optional[Union[int, float]]=None
    protein_per_100g: Optional[float]=None
    carbs_per_100g: Optional[float]=None
    fats_per_100g: Optional[float]=None


class ReadFoodItems(BaseModel):
    name: Optional[str]=None
    calories_per_100g: Optional[Union[int, float]]=None
    protein_per_100g: Optional[float]=None
    carbs_per_100g: Optional[float]=None
    fats_per_100g: Optional[float]=None
    class Config:
        from_attributes = True


class LogEntries(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    quantity: Optional[float]=None
    logged_at_dt: Optional[Any]=None


class ReadLogEntries(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    quantity: Optional[float]=None
    logged_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    ingredients_json: Optional[str]=None
    total_calories: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadRecipes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    ingredients_json: Optional[str]=None
    total_calories: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostRecipes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    ingredients_json: Optional[str]=None
    total_calories: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    ingredients_json: Optional[str]=None
    total_calories: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodItems(BaseModel):
    name: Optional[str]=None
    calories_per_100g: Optional[Union[int, float]]=None
    protein_per_100g: Optional[Any]=None
    carbs_per_100g: Optional[Any]=None
    fats_per_100g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    calories_per_100g: Optional[Union[int, float]]=None
    protein_per_100g: Optional[Any]=None
    carbs_per_100g: Optional[Any]=None
    fats_per_100g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLogEntries(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    quantity: Optional[Any]=None
    logged_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLogEntriesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    quantity: Optional[Any]=None
    logged_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    target_calories: Optional[Union[int, float]]=None
    current_weight: Optional[Any]=None
    activity_level: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    target_calories: Optional[Union[int, float]]=None
    current_weight: Optional[Any]=None
    activity_level: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
