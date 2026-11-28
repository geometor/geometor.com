:navigation: footer
:order: 15
:nav_title: Federated Catalog
:description: Live zero-duplication card directory pulling canonical Book Codices, Projects, Shared People, and External Works directly from all 64 sister GEOMETOR repositories via cards.json.

.. _federated-catalog:

Federated Catalog (Live Pull)
=============================

.. summary::

   This directory pulls live canonical Cards directly from all **64 sister GEOMETOR
   repositories** via ``cards.json`` federation — zero scraped local ``.rst`` copies
   required.

Live Book Codices (Pulled from All Sister Repositories)
-------------------------------------------------------

.. reference-directory::
   :sort: year

   *:type=book

Live GEOMETOR Projects (Pulled from All Sister Repositories)
------------------------------------------------------------

.. collection::
   :template: collection/directory.html
   :sort: title

   *:type=project

Shared People (Pulled from ``geometor/catalog``)
------------------------------------------------

.. people-directory::
   :sort: death_year

   catalog:people/*

External Cited Works (Pulled from ``geometor/catalog``)
-------------------------------------------------------

.. reference-directory::
   :sort: year

   catalog:works/*
