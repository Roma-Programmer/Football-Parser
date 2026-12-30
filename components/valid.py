from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class FixtureStatus(BaseModel):
    long: str
    short: str
    elapsed: Optional[int] = None

class FixtureInfo(BaseModel):
    id: int
    referee: Optional[str] = None
    timezone: str
    date: datetime
    timestamp: int
    status: FixtureStatus

class TeamInfo(BaseModel):
    id: int
    name: str
    winner: Optional[bool] = None


class LeagueInfo(BaseModel):
    id: int
    name: str
    country: str
    season: int
    round: Optional[str] = None

class Teams(BaseModel):
    home: TeamInfo
    away: TeamInfo


class Goals(BaseModel):
    home: Optional[int] = None
    away: Optional[int] = None

class FixtureItem(BaseModel):
    model_config = ConfigDict(extra="ignore")

    fixture: FixtureInfo
    league: LeagueInfo
    teams: Teams
    goals: Goals


class ApiResponse(BaseModel):
    results: int
    response: list[FixtureItem]

class ParamsCheck(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    data: dict[str, str]