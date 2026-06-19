DROP INDEX IF EXISTS images_id_idx;
DROP INDEX IF EXISTS vectors_id_idx;
CREATE INDEX IF NOT EXISTS vectors_id_idx ON vectors (id);
