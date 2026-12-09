# Mobile Vista — full-stack MERN catalog

[Repository](https://github.com/Pranjhi/mobile-viesta-by-mern) · [Sample-catalog demo](https://mobile-vista-pranjhi.vercel.app) · [Setup and validation](https://github.com/Pranjhi/mobile-viesta-by-mern#readme)

![Actual Mobile Vista interface](../assets/projects/mobile-vista-real.jpg)

## Application and architecture

The original management application contains account signup/login, token checks, device CRUD and CSV bulk-upload flows. React and Ant Design provide the management screens; an Express/TypeScript API uses Mongoose and MongoDB. The backend separates routes, controllers, services and repositories, with validation middleware and Swagger annotations.

The newer public catalog adds combined search, brand/OS filtering, numeric price sorting, grid/list views, saved devices, a three-device comparison and CSV export. Saved devices persist in browser storage. Export escapes spreadsheet-formula prefixes, and a failed configured API offers Retry or an explicit sample-catalog choice.

| Source | Responsibility |
| --- | --- |
| `Frontend/src/App.jsx` | Public catalog entry; lazily loads the original management app for classic/non-root routes |
| `Frontend/src/vista/catalog.js` | Pure filtering/sorting, API response checks, sample records, saved-device reads and CSV export |
| `Backend/src/modules/user` | Account routes, password hashing and token-related flows |
| `Backend/src/modules/mobile` | Device CRUD, validation, repository access and bulk-upload processing |

## Scope and verification boundaries

The deployed demo intentionally uses a labelled sample catalog; the MongoDB backend runs locally and is not deployed. It should not be presented as a production authentication or role-based access-control system. The inspected user schema and route guards do not establish complete RBAC, and the existing README documents legacy authentication and upload limitations.

The source includes focused frontend catalog tests and frontend lint/test/build CI, alongside legacy management/backend tests. The backend has startup smoke-test evidence in its README; that is not an authentication audit or complete backend test certification. Setup, isolated MongoDB instructions and validation commands remain in the repository README. No numerical performance improvement is claimed without a benchmark.

[Back to profile](../README.md)
