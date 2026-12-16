# MongoDB beyond CRUD

The existing YouTube Manager already demonstrates indexes, comparisons and a basic aggregation pipeline. This reference deepens those concepts.

## Modeling by access pattern

Embed small bounded data read together (e.g. address snapshot in order). Reference independently changing entities or unbounded collections. Avoid indefinitely growing embedded arrays. Schema flexibility is not absence of design; use application validation and collection validators. BSON includes types beyond JSON, such as ObjectId, date and Decimal128. ObjectId is an identifier, not a substitute for every business key.

## Query and update semantics

Filter documents by equality, comparison, logical operators and array conditions. Dot notation can match different array elements; use $elemMatch when predicates must match the same element. Projection selects returned fields; sort and limit control result size. Use $set for replacement of fields, $inc for atomic increments, $push for append, $addToSet for unique additions (not whole-array deduplication). Check matched_count vs modified_count. Single-document writes are atomic; multi-document workflows require deliberate consistency design.

## Aggregation

A pipeline transforms a stream of documents: $match filters, $project shapes fields, $group aggregates, $sort orders, $limit bounds output, $unwind expands arrays, $lookup joins related collections. Early selective $match can reduce work. Group/sort may consume memory; indexes and pipeline plans matter. Group output is not ordered unless explicitly sorted.

## Indexes

Single-field, compound, unique, multikey, TTL and partial indexes solve different needs. Compound prefix and equality/sort/range patterns influence usefulness. An index costs storage and write overhead. TTL deletion is asynchronous, not an exact scheduler. Inspect explain output; do not assert a fixed plan or speed. Use a unique business key for deduplication when appropriate.

## Consistency and transactions

Read concern, write concern and read preference address different issues. Majority acknowledgment is not a universal guarantee of latest read from every replica. Multi-document transactions require supported deployments (replica set or sharded cluster), careful retries and short lifetimes. They are not needed for all single-document updates. The optional live lab intentionally avoids requiring a replica set.

See [live lab](../project/02_queries_indexes_aggregation.py).
