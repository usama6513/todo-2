# Data Models

## User
Represents a user of the application.

| Field | Type | Description | Constraints |
|---|---|---|---|
| id | integer | Primary key | Unique, auto-incrementing |
| email | string | User's email address | Unique, not null |
| password_hash | string | Hashed user password | Not null |

## Todo
Represents a single todo item.

| Field | Type | Description | Constraints |
|---|---|---|---|
| id | integer | Primary key | Unique, auto-incrementing |
| title | string | The title of the todo | Not null |
| description | string | A description of the todo | |
| completed | boolean | The completion status of the todo | Not null, defaults to false |
| owner_id | integer | Foreign key to the `user` table | Not null |
