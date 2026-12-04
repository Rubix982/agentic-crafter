# R-167 · Loading related rows in Django, Rails and SQLAlchemy, from memory

Written 2026-12-05 by Claude from memory, before reading the docs.

OR1 Django "Database access optimization": profile first (django-debug-toolbar, connection.queries, QuerySet.explain()); use standard DB optimisation (indexes, field types); understand QuerySets: they are lazy and cached once evaluated; iterator() for large sets.
OR2 Django: "Do database work in the database rather than in Python" — filter/exclude, F expressions, annotate/aggregate; use raw SQL if needed.
OR3 Django: "Retrieve everything at once if you know you will need it": select_related() follows foreign keys and one-to-one relations with a SQL JOIN in the same query; prefetch_related() does a separate query per relation (for many-to-many and reverse foreign keys) and joins in Python.
OR4 Django: "Don't retrieve things you don't need": values()/values_list(), defer()/only(), count() rather than len(qs), exists() rather than if qs; bulk_create/bulk_update; use foreign key values directly (obj.fk_id) instead of fetching the related object.
OR5 Rails "Active Record Query Interface", Eager Loading Associations: the N + 1 queries problem example — Book.limit(10) then book.author.last_name → 11 queries; includes(:author) → 2 queries; preload and eager_load as explicit variants (eager_load uses a LEFT OUTER JOIN; preload separate queries); includes picks one.
OR6 Rails strict_loading: mark a relation (or model/app config) so that lazy loading raises ActiveRecord::StrictLoadingViolationError; strict_loading_by_default config.
OR7 SQLAlchemy "Relationship Loading Techniques": lazy loading ("select") is the default; joinedload, selectinload (recommended for collections; IN with primary keys), subqueryload (legacy), raiseload to raise on lazy access, noload; set per relationship (lazy=...) or per query with options().
OR8 SQLAlchemy docs say selectinload is the most simple and efficient for collections in most cases, joinedload best for many-to-one; the "N plus one problem" is named in the docs.
