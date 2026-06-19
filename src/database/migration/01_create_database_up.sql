-- Active: 1775530059812@@127.0.0.1@5432@vector_db
DROP TABLE IF EXISTS images CASCADE;
DROP TABLE IF EXISTS vectors CASCADE;

CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS vectors (
	id SERIAL PRIMARY KEY,
	img_path TEXT UNIQUE,
	lbp_histogram VECTOR(10),
	hu_moments VECTOR(7),
	hog_features VECTOR(3780),
	color_histogram VECTOR(128),
	spatial_color_histogram VECTOR(512),
	color_moments VECTOR(9),
	pca_features VECTOR(128)
);

TRUNCATE TABLE vectors;