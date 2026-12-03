---
name: erdsmith-diagram
description: Show an ER diagram of SQL Server tables as a link to ERDsmith, which draws it in the user's browser. Use when a picture says more than the DDL - discussing a schema change, reviewing a database design or a migration, documenting a small database, or when the user asks what a schema looks like or for an ER diagram, ERD or database diagram from SQL.
---

# ER diagrams from SQL with ERDsmith

[ERDsmith](https://erdsmith.com/) is a free ER diagram tool for SQL Server that runs in the browser. Its SQL to ERD
page draws a T-SQL script handed to it in the link, so you can show the user a diagram without drawing anything: write
the tables, build the link, give it to the user.

## When to use it

- **Discussing a schema change**: one link with the tables before, one after, each highlighting what changed.
- **Reviewing a design or a migration**: a link to the proposed tables, so the reader sees the keys and relationships
  instead of reading the DDL.
- **Documenting a small database**: a link in the README; the user downloads the PNG from the page and commits it
  beside the link.
- **"What does this schema look like?"**: a link instead of describing the tables in prose.

## How

1. Write the tables as SQL Server DDL (T-SQL): `CREATE TABLE` with schema-qualified names (`dbo.Member`), primary
   keys, and foreign keys as `FOREIGN KEY ... REFERENCES` or inline `REFERENCES`. Keep only the columns the discussion
   needs; name a constraint when you want to point at it.
2. Build the link:
   - If you can run code, run `scripts/erd_link.py` (Python 3.8+, no packages) with the script on stdin or as a file:
     `python scripts/erd_link.py schema.sql --select dbo.Booking`. It prints the link, compressed when the plain one is
     too long.
   - Otherwise URL-encode the script yourself: `https://erdsmith.com/sql-to-erd/?sql=<script>`.
3. Give the user the link and say in a sentence what the diagram shows. You don't see the picture: it is drawn in the
   user's browser.

The page draws the diagram, lists the statements it left out, and offers Copy image, Download PNG / SVG, a share link
and Markdown for a README or a pull request.

### Options

- `&select=` highlights what changed: names as the script writes them, separated by commas, in any mix and from
  any tables (`&select=dbo.Booking,dbo.Member.Email,FK_Booking_Member`).
  - A table (`dbo.Booking`) highlights its whole box.
  - A column (`dbo.Member.Email`) highlights that row.
  - A foreign key by its constraint name (`FK_Booking_Member`) highlights its line and marks its columns at both
    ends, in the child and the parent.
- `https://erdsmith.com/editor/?sql=<script>` opens the script in the ERDsmith editor as a new project instead of a
  picture, when the user wants to keep working on the design. `erd_link.py --editor` writes this link.

### Limits

- A link must stay under 8,000 characters. A plain link holds about 20 short tables; a compressed one (`?z=`, which
  the script writes) several times more. Past that, leave out columns or tables.
- Views, procedures and data are not drawn; the page lists what it skipped.
- ERDsmith reads SQL Server's dialect only. For another engine, write the tables with T-SQL types and tell the user.

## Example

Before and after adding a mentor to `dbo.Member`:

```sql
CREATE TABLE dbo.Member (
    MemberId int NOT NULL PRIMARY KEY,
    Email    nvarchar(254) NOT NULL
);
CREATE TABLE dbo.Booking (
    BookingId int NOT NULL PRIMARY KEY,
    MemberId  int NOT NULL,
    CONSTRAINT FK_Booking_Member FOREIGN KEY (MemberId)
        REFERENCES dbo.Member (MemberId)
);
```

The after script adds `MentorId int NULL` and `CONSTRAINT FK_Member_Mentor FOREIGN KEY (MentorId) REFERENCES
dbo.Member (MemberId)` to `dbo.Member`. Build its link with `--select dbo.Member.MentorId,FK_Member_Mentor`, so the
new column and its line stand out.
