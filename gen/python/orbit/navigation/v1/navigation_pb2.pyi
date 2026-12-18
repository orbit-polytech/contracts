from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GeoPoint(_message.Message):
    __slots__ = ("lat", "lon")
    LAT_FIELD_NUMBER: _ClassVar[int]
    LON_FIELD_NUMBER: _ClassVar[int]
    lat: float
    lon: float
    def __init__(self, lat: _Optional[float] = ..., lon: _Optional[float] = ...) -> None: ...

class ExternalLinks(_message.Message):
    __slots__ = ("yandex_maps_url", "dgis_url", "mpunav_url")
    YANDEX_MAPS_URL_FIELD_NUMBER: _ClassVar[int]
    DGIS_URL_FIELD_NUMBER: _ClassVar[int]
    MPUNAV_URL_FIELD_NUMBER: _ClassVar[int]
    yandex_maps_url: str
    dgis_url: str
    mpunav_url: str
    def __init__(self, yandex_maps_url: _Optional[str] = ..., dgis_url: _Optional[str] = ..., mpunav_url: _Optional[str] = ...) -> None: ...

class MetroAccess(_message.Message):
    __slots__ = ("station", "line", "exit_hint", "transit_hint", "walk_minutes")
    STATION_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    EXIT_HINT_FIELD_NUMBER: _ClassVar[int]
    TRANSIT_HINT_FIELD_NUMBER: _ClassVar[int]
    WALK_MINUTES_FIELD_NUMBER: _ClassVar[int]
    station: str
    line: str
    exit_hint: str
    transit_hint: str
    walk_minutes: int
    def __init__(self, station: _Optional[str] = ..., line: _Optional[str] = ..., exit_hint: _Optional[str] = ..., transit_hint: _Optional[str] = ..., walk_minutes: _Optional[int] = ...) -> None: ...

class CampusInfo(_message.Message):
    __slots__ = ("id", "short_code", "name", "address", "geo", "buildings", "metro_access", "links", "has_indoor_graph")
    ID_FIELD_NUMBER: _ClassVar[int]
    SHORT_CODE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    GEO_FIELD_NUMBER: _ClassVar[int]
    BUILDINGS_FIELD_NUMBER: _ClassVar[int]
    METRO_ACCESS_FIELD_NUMBER: _ClassVar[int]
    LINKS_FIELD_NUMBER: _ClassVar[int]
    HAS_INDOOR_GRAPH_FIELD_NUMBER: _ClassVar[int]
    id: str
    short_code: str
    name: str
    address: str
    geo: GeoPoint
    buildings: _containers.RepeatedScalarFieldContainer[str]
    metro_access: _containers.RepeatedCompositeFieldContainer[MetroAccess]
    links: ExternalLinks
    has_indoor_graph: bool
    def __init__(self, id: _Optional[str] = ..., short_code: _Optional[str] = ..., name: _Optional[str] = ..., address: _Optional[str] = ..., geo: _Optional[_Union[GeoPoint, _Mapping]] = ..., buildings: _Optional[_Iterable[str]] = ..., metro_access: _Optional[_Iterable[_Union[MetroAccess, _Mapping]]] = ..., links: _Optional[_Union[ExternalLinks, _Mapping]] = ..., has_indoor_graph: bool = ...) -> None: ...

class POIInfo(_message.Message):
    __slots__ = ("id", "campus_id", "name", "category", "building", "floor", "room", "schedule_hours", "phone", "email", "note", "links")
    ID_FIELD_NUMBER: _ClassVar[int]
    CAMPUS_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    BUILDING_FIELD_NUMBER: _ClassVar[int]
    FLOOR_FIELD_NUMBER: _ClassVar[int]
    ROOM_FIELD_NUMBER: _ClassVar[int]
    SCHEDULE_HOURS_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    LINKS_FIELD_NUMBER: _ClassVar[int]
    id: str
    campus_id: str
    name: str
    category: str
    building: str
    floor: int
    room: str
    schedule_hours: str
    phone: str
    email: str
    note: str
    links: ExternalLinks
    def __init__(self, id: _Optional[str] = ..., campus_id: _Optional[str] = ..., name: _Optional[str] = ..., category: _Optional[str] = ..., building: _Optional[str] = ..., floor: _Optional[int] = ..., room: _Optional[str] = ..., schedule_hours: _Optional[str] = ..., phone: _Optional[str] = ..., email: _Optional[str] = ..., note: _Optional[str] = ..., links: _Optional[_Union[ExternalLinks, _Mapping]] = ...) -> None: ...

class ResolvedLocation(_message.Message):
    __slots__ = ("found", "status", "normalized_code", "campus", "building", "floor", "room", "poi", "links", "message")
    FOUND_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    NORMALIZED_CODE_FIELD_NUMBER: _ClassVar[int]
    CAMPUS_FIELD_NUMBER: _ClassVar[int]
    BUILDING_FIELD_NUMBER: _ClassVar[int]
    FLOOR_FIELD_NUMBER: _ClassVar[int]
    ROOM_FIELD_NUMBER: _ClassVar[int]
    POI_FIELD_NUMBER: _ClassVar[int]
    LINKS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    found: bool
    status: str
    normalized_code: str
    campus: CampusInfo
    building: str
    floor: int
    room: str
    poi: POIInfo
    links: ExternalLinks
    message: str
    def __init__(self, found: bool = ..., status: _Optional[str] = ..., normalized_code: _Optional[str] = ..., campus: _Optional[_Union[CampusInfo, _Mapping]] = ..., building: _Optional[str] = ..., floor: _Optional[int] = ..., room: _Optional[str] = ..., poi: _Optional[_Union[POIInfo, _Mapping]] = ..., links: _Optional[_Union[ExternalLinks, _Mapping]] = ..., message: _Optional[str] = ...) -> None: ...

class RouteStep(_message.Message):
    __slots__ = ("order", "kind", "instruction", "building", "floor", "estimated_minutes")
    ORDER_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    INSTRUCTION_FIELD_NUMBER: _ClassVar[int]
    BUILDING_FIELD_NUMBER: _ClassVar[int]
    FLOOR_FIELD_NUMBER: _ClassVar[int]
    ESTIMATED_MINUTES_FIELD_NUMBER: _ClassVar[int]
    order: int
    kind: str
    instruction: str
    building: str
    floor: int
    estimated_minutes: int
    def __init__(self, order: _Optional[int] = ..., kind: _Optional[str] = ..., instruction: _Optional[str] = ..., building: _Optional[str] = ..., floor: _Optional[int] = ..., estimated_minutes: _Optional[int] = ...) -> None: ...

class ResolveLocationRequest(_message.Message):
    __slots__ = ("query", "campus_hint")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    CAMPUS_HINT_FIELD_NUMBER: _ClassVar[int]
    query: str
    campus_hint: str
    def __init__(self, query: _Optional[str] = ..., campus_hint: _Optional[str] = ...) -> None: ...

class ResolveLocationResponse(_message.Message):
    __slots__ = ("location",)
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    location: ResolvedLocation
    def __init__(self, location: _Optional[_Union[ResolvedLocation, _Mapping]] = ...) -> None: ...

class BuildRouteRequest(_message.Message):
    __slots__ = ("target_query", "from_query", "campus_hint", "prefer_indoor")
    TARGET_QUERY_FIELD_NUMBER: _ClassVar[int]
    FROM_QUERY_FIELD_NUMBER: _ClassVar[int]
    CAMPUS_HINT_FIELD_NUMBER: _ClassVar[int]
    PREFER_INDOOR_FIELD_NUMBER: _ClassVar[int]
    target_query: str
    from_query: str
    campus_hint: str
    prefer_indoor: bool
    def __init__(self, target_query: _Optional[str] = ..., from_query: _Optional[str] = ..., campus_hint: _Optional[str] = ..., prefer_indoor: bool = ...) -> None: ...

class BuildRouteResponse(_message.Message):
    __slots__ = ("found", "status", "destination", "origin", "steps", "total_minutes", "has_indoor_route", "links", "summary", "warning")
    FOUND_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    DESTINATION_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    STEPS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_MINUTES_FIELD_NUMBER: _ClassVar[int]
    HAS_INDOOR_ROUTE_FIELD_NUMBER: _ClassVar[int]
    LINKS_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    WARNING_FIELD_NUMBER: _ClassVar[int]
    found: bool
    status: str
    destination: ResolvedLocation
    origin: ResolvedLocation
    steps: _containers.RepeatedCompositeFieldContainer[RouteStep]
    total_minutes: int
    has_indoor_route: bool
    links: ExternalLinks
    summary: str
    warning: str
    def __init__(self, found: bool = ..., status: _Optional[str] = ..., destination: _Optional[_Union[ResolvedLocation, _Mapping]] = ..., origin: _Optional[_Union[ResolvedLocation, _Mapping]] = ..., steps: _Optional[_Iterable[_Union[RouteStep, _Mapping]]] = ..., total_minutes: _Optional[int] = ..., has_indoor_route: bool = ..., links: _Optional[_Union[ExternalLinks, _Mapping]] = ..., summary: _Optional[str] = ..., warning: _Optional[str] = ...) -> None: ...

class ListCampusesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListCampusesResponse(_message.Message):
    __slots__ = ("campuses",)
    CAMPUSES_FIELD_NUMBER: _ClassVar[int]
    campuses: _containers.RepeatedCompositeFieldContainer[CampusInfo]
    def __init__(self, campuses: _Optional[_Iterable[_Union[CampusInfo, _Mapping]]] = ...) -> None: ...

class SearchPOIRequest(_message.Message):
    __slots__ = ("query", "campus_id", "category", "limit")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    CAMPUS_ID_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    query: str
    campus_id: str
    category: str
    limit: int
    def __init__(self, query: _Optional[str] = ..., campus_id: _Optional[str] = ..., category: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class SearchPOIResponse(_message.Message):
    __slots__ = ("items",)
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[POIInfo]
    def __init__(self, items: _Optional[_Iterable[_Union[POIInfo, _Mapping]]] = ...) -> None: ...
