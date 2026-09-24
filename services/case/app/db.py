from threading import Lock

from .deps import CurrentUser
<<<<<<< HEAD
<<<<<<< HEAD
=======
>>>>>>> SCRUM-29-task---4-implement-the-react-case
from .models import Action, Case, Engineer, utc_now
from .schemas import ApproveCaseRequest, AssignCaseRequest, CreateCaseRequest


AVAILABLE_ENGINEERS = [
    Engineer(id="maya-chen", name="Maya Chen", role="Platform engineer"),
    Engineer(id="noah-williams", name="Noah Williams", role="Systems engineer"),
    Engineer(id="sofia-patel", name="Sofia Patel", role="Application engineer"),
]
<<<<<<< HEAD
=======
from .models import Action, Case, utc_now
from .schemas import ApproveCaseRequest, CreateCaseRequest, UpdateCaseRequest
>>>>>>> SCRUM-20-task---4-implement-the-react-case-update
=======
>>>>>>> SCRUM-29-task---4-implement-the-react-case


class CaseRepository:
    """In-memory development repository; replace with PostgreSQL persistence."""

    def __init__(self) -> None:
        self._items: dict[str, Case] = {}
        self._lock = Lock()

    def list(self) -> list[Case]:
        return sorted(self._items.values(), key=lambda item: item.created_at, reverse=True)

    def get(self, case_id: str) -> Case | None:
        return self._items.get(case_id)

    def engineers(self) -> list[Engineer]:
        return AVAILABLE_ENGINEERS.copy()

    def create(self, payload: CreateCaseRequest, user: CurrentUser) -> Case:
        item = Case(title=payload.title, summary=payload.summary)
        item.actions.append(Action(action="case.created", actor=user.id))
        with self._lock:
            self._items[item.id] = item
        return item

    def approve(
        self,
        case_id: str,
        payload: ApproveCaseRequest,
        user: CurrentUser,
    ) -> Case | None:
        with self._lock:
            item = self._items.get(case_id)
            if item is None:
                return None
            item.status = "approved"
            item.updated_at = utc_now()
            item.actions.append(
                Action(action=f"diagnosis.approved: {payload.note}", actor=user.id)
            )
            return item

<<<<<<< HEAD
<<<<<<< HEAD
=======
>>>>>>> SCRUM-29-task---4-implement-the-react-case
    def assign(
        self,
        case_id: str,
        payload: AssignCaseRequest,
        user: CurrentUser,
    ) -> Case | None:
        engineer = next((item for item in AVAILABLE_ENGINEERS if item.id == payload.engineer_id), None)
        if engineer is None:
            return None
<<<<<<< HEAD
=======
    def update(
        self,
        case_id: str,
        payload: UpdateCaseRequest,
        user: CurrentUser,
    ) -> Case | None:
>>>>>>> SCRUM-20-task---4-implement-the-react-case-update
=======
>>>>>>> SCRUM-29-task---4-implement-the-react-case
        with self._lock:
            item = self._items.get(case_id)
            if item is None:
                return None
<<<<<<< HEAD
<<<<<<< HEAD
            item.assigned_engineer = engineer
            item.updated_at = utc_now()
            item.actions.append(Action(action=f"case.assigned: {engineer.name}", actor=user.id))
=======
            item.title = payload.title
            item.summary = payload.summary
            item.priority = payload.priority
            item.status = payload.status
            item.updated_at = utc_now()
            item.actions.append(Action(action="case.updated", actor=user.id))
>>>>>>> SCRUM-20-task---4-implement-the-react-case-update
=======
            item.assigned_engineer = engineer
            item.updated_at = utc_now()
            item.actions.append(Action(action=f"case.assigned: {engineer.name}", actor=user.id))
>>>>>>> SCRUM-29-task---4-implement-the-react-case
            return item


repository = CaseRepository()
