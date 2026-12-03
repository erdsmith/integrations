# ERDsmith integrations

Ways for AI agents and other tools to use [ERDsmith](https://erdsmith.com/), the free ER diagram tool for SQL Server.

## Agent skill: ER diagrams from SQL

[`skills/erdsmith-diagram`](skills/erdsmith-diagram/SKILL.md) teaches an agent to show an ER diagram of SQL Server
tables as a link: it writes the T-SQL, builds a link to [SQL to ERD](https://erdsmith.com/sql-to-erd/), and the
diagram is drawn in your browser. Useful when you discuss a schema change (before and after, the change highlighted),
review a design or a migration, or document a small database.

Install:

- **Claude Code**: copy the `skills/erdsmith-diagram` folder into `~/.claude/skills/` (every project) or into a
  project's `.claude/skills/`.
- **Claude apps**: zip the `erdsmith-diagram` folder and upload it as a custom skill.
- **Other agents**: add the contents of `SKILL.md` to the agent's instructions, or point it at
  [erdsmith.com/llms.txt](https://erdsmith.com/llms.txt).

`scripts/erd_link.py` builds the link (Python 3.8+, no packages):

```sh
python skills/erdsmith-diagram/scripts/erd_link.py schema.sql --select dbo.Booking
```

## Feedback

Questions and ideas: [erdsmith/feedback](https://github.com/erdsmith/feedback/discussions).

## License

[MIT](LICENSE)
