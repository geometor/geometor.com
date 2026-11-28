:navigation: footer
:order: 15
:nav_title: Federated Catalog
:description: Live zero-duplication card directory pulling canonical Book Codices, People, External Works, and Shared Terms directly from sister repositories via Intersphinx and cards.json.

.. _federated-catalog-pilot:

Federated Catalog (Live Pull)
=============================

.. summary::

   This directory pulls live canonical Cards directly from sister repositories
   (``aristotle``, ``euclid``, ``hoenen``, and ``catalog``) via Intersphinx and
   ``cards.json`` — zero scraped local ``.rst`` copies required.

Live Book Codices (Pulled from Author Repos)
--------------------------------------------

.. reference-directory::
   :sort: year

   euclid:type=book
   aristotle:type=book
   hoenen:type=book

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
