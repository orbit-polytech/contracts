from google.protobuf import field_mask_pb2 as _field_mask_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from orbit.tasks.v1 import tasks_pb2 as _tasks_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GroupTask(_message.Message):
    __slots__ = ("id", "board_id", "created_by", "title", "description", "priority", "due_at", "subject_name", "my_status", "my_completed_at", "created_at", "updated_at", "done_count", "in_progress_count")
    ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_FIELD_NUMBER: _ClassVar[int]
    DUE_AT_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_NAME_FIELD_NUMBER: _ClassVar[int]
    MY_STATUS_FIELD_NUMBER: _ClassVar[int]
    MY_COMPLETED_AT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    DONE_COUNT_FIELD_NUMBER: _ClassVar[int]
    IN_PROGRESS_COUNT_FIELD_NUMBER: _ClassVar[int]
    id: str
    board_id: str
    created_by: str
    title: str
    description: str
    priority: _tasks_pb2.TaskPriority
    due_at: _timestamp_pb2.Timestamp
    subject_name: str
    my_status: _tasks_pb2.TaskStatus
    my_completed_at: _timestamp_pb2.Timestamp
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    done_count: int
    in_progress_count: int
    def __init__(self, id: _Optional[str] = ..., board_id: _Optional[str] = ..., created_by: _Optional[str] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., priority: _Optional[_Union[_tasks_pb2.TaskPriority, str]] = ..., due_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., subject_name: _Optional[str] = ..., my_status: _Optional[_Union[_tasks_pb2.TaskStatus, str]] = ..., my_completed_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., done_count: _Optional[int] = ..., in_progress_count: _Optional[int] = ...) -> None: ...

class GroupTaskCompletion(_message.Message):
    __slots__ = ("user_id", "status", "completed_at", "updated_at")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    COMPLETED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    status: _tasks_pb2.TaskStatus
    completed_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    def __init__(self, user_id: _Optional[str] = ..., status: _Optional[_Union[_tasks_pb2.TaskStatus, str]] = ..., completed_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CreateGroupTaskRequest(_message.Message):
    __slots__ = ("user_id", "board_id", "title", "description", "priority", "due_at", "subject_name")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_FIELD_NUMBER: _ClassVar[int]
    DUE_AT_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_NAME_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    board_id: str
    title: str
    description: str
    priority: _tasks_pb2.TaskPriority
    due_at: _timestamp_pb2.Timestamp
    subject_name: str
    def __init__(self, user_id: _Optional[str] = ..., board_id: _Optional[str] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., priority: _Optional[_Union[_tasks_pb2.TaskPriority, str]] = ..., due_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., subject_name: _Optional[str] = ...) -> None: ...

class CreateGroupTaskResponse(_message.Message):
    __slots__ = ("task",)
    TASK_FIELD_NUMBER: _ClassVar[int]
    task: GroupTask
    def __init__(self, task: _Optional[_Union[GroupTask, _Mapping]] = ...) -> None: ...

class GetGroupTaskRequest(_message.Message):
    __slots__ = ("user_id", "id")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    id: str
    def __init__(self, user_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class GetGroupTaskResponse(_message.Message):
    __slots__ = ("task",)
    TASK_FIELD_NUMBER: _ClassVar[int]
    task: GroupTask
    def __init__(self, task: _Optional[_Union[GroupTask, _Mapping]] = ...) -> None: ...

class ListGroupTasksRequest(_message.Message):
    __slots__ = ("user_id", "board_id", "my_status", "subject_name", "due_from", "due_to", "page_size", "page_token")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    MY_STATUS_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_NAME_FIELD_NUMBER: _ClassVar[int]
    DUE_FROM_FIELD_NUMBER: _ClassVar[int]
    DUE_TO_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    board_id: str
    my_status: _tasks_pb2.TaskStatus
    subject_name: str
    due_from: _timestamp_pb2.Timestamp
    due_to: _timestamp_pb2.Timestamp
    page_size: int
    page_token: str
    def __init__(self, user_id: _Optional[str] = ..., board_id: _Optional[str] = ..., my_status: _Optional[_Union[_tasks_pb2.TaskStatus, str]] = ..., subject_name: _Optional[str] = ..., due_from: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., due_to: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ...) -> None: ...

class ListGroupTasksResponse(_message.Message):
    __slots__ = ("tasks", "next_page_token")
    TASKS_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    tasks: _containers.RepeatedCompositeFieldContainer[GroupTask]
    next_page_token: str
    def __init__(self, tasks: _Optional[_Iterable[_Union[GroupTask, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class UpdateGroupTaskRequest(_message.Message):
    __slots__ = ("user_id", "id", "title", "description", "priority", "due_at", "subject_name", "update_mask")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_FIELD_NUMBER: _ClassVar[int]
    DUE_AT_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_NAME_FIELD_NUMBER: _ClassVar[int]
    UPDATE_MASK_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    id: str
    title: str
    description: str
    priority: _tasks_pb2.TaskPriority
    due_at: _timestamp_pb2.Timestamp
    subject_name: str
    update_mask: _field_mask_pb2.FieldMask
    def __init__(self, user_id: _Optional[str] = ..., id: _Optional[str] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., priority: _Optional[_Union[_tasks_pb2.TaskPriority, str]] = ..., due_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., subject_name: _Optional[str] = ..., update_mask: _Optional[_Union[_field_mask_pb2.FieldMask, _Mapping]] = ...) -> None: ...

class UpdateGroupTaskResponse(_message.Message):
    __slots__ = ("task",)
    TASK_FIELD_NUMBER: _ClassVar[int]
    task: GroupTask
    def __init__(self, task: _Optional[_Union[GroupTask, _Mapping]] = ...) -> None: ...

class DeleteGroupTaskRequest(_message.Message):
    __slots__ = ("user_id", "id")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    id: str
    def __init__(self, user_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class DeleteGroupTaskResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListGroupTaskCompletionsRequest(_message.Message):
    __slots__ = ("user_id", "id", "status", "page_size", "page_token")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PAGE_SIZE_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    id: str
    status: _tasks_pb2.TaskStatus
    page_size: int
    page_token: str
    def __init__(self, user_id: _Optional[str] = ..., id: _Optional[str] = ..., status: _Optional[_Union[_tasks_pb2.TaskStatus, str]] = ..., page_size: _Optional[int] = ..., page_token: _Optional[str] = ...) -> None: ...

class ListGroupTaskCompletionsResponse(_message.Message):
    __slots__ = ("completions", "next_page_token")
    COMPLETIONS_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    completions: _containers.RepeatedCompositeFieldContainer[GroupTaskCompletion]
    next_page_token: str
    def __init__(self, completions: _Optional[_Iterable[_Union[GroupTaskCompletion, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class SetMyGroupTaskStatusRequest(_message.Message):
    __slots__ = ("user_id", "id", "status")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    id: str
    status: _tasks_pb2.TaskStatus
    def __init__(self, user_id: _Optional[str] = ..., id: _Optional[str] = ..., status: _Optional[_Union[_tasks_pb2.TaskStatus, str]] = ...) -> None: ...

class SetMyGroupTaskStatusResponse(_message.Message):
    __slots__ = ("task",)
    TASK_FIELD_NUMBER: _ClassVar[int]
    task: GroupTask
    def __init__(self, task: _Optional[_Union[GroupTask, _Mapping]] = ...) -> None: ...
