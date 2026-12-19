"""Day 2 · The job board bouncer

Job postings arrive from scrapers and forms, and they're messy. Your job: let the good ones in
as clean Pydantic models, and turn the bad ones away with a clear reason.

Run `python quest.py 2` after each TODO.
"""
from pydantic import BaseModel, HttpUrl, Field, ValidationError, field_validator, model_validator  # noqa: F401


class JobPosting(BaseModel):
      
    # TODO 2.1 · Add these fields:
      title: str
      company: str
      url: HttpUrl
      salary_lpa: float | None = Field(default=None, ge=0)
      remote: bool = Field(default=False)
      location: str | None=None


    # TODO 2.2 · Clean up the title with a @field_validator("title"):
      @field_validator("title")
      def clean_title(cls, value: str) -> str:
        cleaned = " ".join(value.split())  # Remove extra spaces
        if not cleaned:
            raise ValueError("title can't be empty")
        return cleaned


    # TODO 2.3 · Add a @model_validator(mode="after"):
    #   an on-site job (remote is False) must have a location.
    #   If it's missing, raise ValueError("location is required for on-site jobs"). Return self otherwise.
      @model_validator(mode="after")
      def check_Location(cls, values):
        if not values.remote and not values.location:
            raise ValueError("location is required for on-site jobs")
        return values


def parse_postings(raw: list[dict]) -> tuple[list[JobPosting], list[str]]:
    """TODO 2.4 · Validate every record.

    Return (valid_postings, errors). For each bad record add ONE error string, using the first error
    Pydantic reports, in this exact format:  "record {index}: {field}: {message}"
    e.g. "record 3: url: Input should be a valid URL, relative URL without a base"
    (index starts at 0; field is the first item of the error's "loc", or "posting" if loc is empty)
    """
    valid_postings = []
    errors = []

    for index, record in enumerate(raw):
        try:
            # Validate the record using JobPosting
            posting = JobPosting(**record)
            valid_postings.append(posting)
        except ValidationError as e:
            # Extract the first error from the ValidationError
            first_error = e.errors()[0]
            field = first_error["loc"][0] if first_error["loc"] else "posting"
            message = first_error["msg"]
            # Format the error message
            errors.append(f"record {index}: {field}: {message}")

    return valid_postings, errors
