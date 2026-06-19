# AI Agent Guidelines for SearchEngine_AnimalImage

## Project Overview
A PyQt6-based desktop application for searching similar animal images using computer vision and vector similarity search. Uses PostgreSQL with pgvector extension for efficient feature-based image retrieval.

## Setup & Environment
### Quick Start
```bash
# Windows
python -m venv .venv
.venv/Scripts/activate
pip install -r requirements.txt
docker-compose up -d db

# Linux
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
docker-compose up -d db
```

### Database
- **Container**: PostgreSQL 15 + pgvector extension (via Docker)
- **Credentials**: admin/admin123456, database: vector_db
- **Schema**: Automatically created by `PGVectorRepo._ensure_schema()`
- **Vectors**: 6 feature columns with predefined dimensions (see `src/database/pgvector_repo.py`)

## Architecture

### Layered Structure
- **UI Layer** (`src/app/`): PyQt6 GUI with MVC pattern
  - `main_window.py`: Main window UI
  - `app_controller.py`: Business logic controller
- **Domain Layer** (`src/domain/`): Core features
  - `feature_extractor.py`: Extracts 6 feature groups with weighted scoring
  - `standard_image.py`: Image preprocessing (resizes to 224×224)
- **Engine Layer** (`src/engine/search_image.py`): Vector similarity search with fallback
- **Database Layer** (`src/database/`): pgvector operations
- **Config** (`src/config/setting.py`): All configurable parameters

### Feature Extraction
**6 Feature Groups** (in `src/domain/features/`):
| Feature | Dimension | Default Weight | File |
|---------|-----------|---------------|----|
| LBP Histogram | 10 | 0.25 | `lbp.py` |
| Hu Moments | 7 | 0.03 | `hu.py` |
| HOG Features | 3780 | 0.30 | `hog.py` |
| Color Histogram | 128 | 0.07 | `color_histogram.py` |
| Spatial Color Histogram | 512 | 0.20 | `color_histogram.py` |
| Color Moments | 9 | 0.15 | `color_moments.py` |

**Note**: Features are extracted in order defined by `FEATURE_ORDER` constant.

### Search Process
1. Standardize query image (224×224)
2. Extract all 6 feature groups
3. Apply weighted scoring (default weights defined in `feature_extractor.py`)
4. Query pgvector with L2 distance (configurable metric)
5. Return top K results (default: 5)
6. **Fallback**: If no results, retry with cosine metric (configurable)

## Key Files & Patterns

| File | Purpose |
|------|---------|
| `src/app/main.py` | Application entry point |
| `src/engine/search_image.py` | Search/similarity logic; defines `_build_runtime_weights()` for priority feature handling |
| `src/domain/feature_extractor.py` | Feature extraction API; defines `FEATURE_ORDER` and `DEFAULT_WEIGHTS` |
| `src/database/pgvector_repo.py` | Database schema and operations; hardcoded vector dimensions in `feature_columns` dict |
| `src/config/setting.py` | All runtime configuration: `SEARCH_TOP_K`, `SEARCH_METRIC`, `PRIORITY_FEATURE_OPTIONS`, etc. |
| `insert_data.py` | Batch database population script (check before modifying schema) |

## Development Conventions

### Configuration
**All settings in `src/config/setting.py`** — Never hardcode values. Current options:
- `SEARCH_TOP_K`: Number of results to return
- `SEARCH_METRIC`: "l2" (default) or "cosine"
- `SEARCH_PRIORITY_FEATURE`: Priority feature for reranking or "none"
- `IMAGE_TARGET_SIZE`: Standardization size (224×224)
- `SEARCH_ENABLE_FALLBACK`, `SEARCH_FALLBACK_METRIC`: Fallback search behavior

### Feature Dimensions
**CRITICAL**: Vector dimensions are hardcoded in two places and must stay synchronized:
1. `src/database/pgvector_repo.py` → `feature_columns` dict
2. Feature implementation (e.g., `color_histogram.py`) → actual output shape

If you modify feature extraction, update both locations.

### Image Data
- Format: Organized by animal type in `data/{animal}/` (camel, cow, elephant, etc.)
- Preprocessing: `src/domain/standard_image.py` (resizes to `IMAGE_TARGET_SIZE`)

## Common Tasks

### Adding a New Feature
1. Create extractor function in `src/domain/features/new_feature.py`
2. Import and add to `extract_feature_groups()` in `src/domain/feature_extractor.py`
3. Add vector dimension to `src/database/pgvector_repo.py` → `feature_columns`
4. Update `DEFAULT_WEIGHTS` in `feature_extractor.py`
5. Update SQL migration if schema changes (`src/database/migration/`)
6. Test with `notebook/02_type_of_feature.ipynb`

### Modifying Search Behavior
- **Weights**: Edit `DEFAULT_WEIGHTS` in `src/domain/feature_extractor.py`
- **Metric**: Set `SEARCH_METRIC` in `src/config/setting.py`
- **Top K results**: Adjust `SEARCH_TOP_K` in settings
- **Priority feature logic**: Modify `_build_runtime_weights()` in `src/engine/search_image.py`

## Testing & Notebooks
- `notebook/00_training_yolo_model.ipynb`: YOLO training
- `notebook/01_yolo_preprocessing.ipynb`: Preprocessing pipeline
- `notebook/02_type_of_feature.ipynb`: Feature extraction testing

## Common Pitfalls
1. **Vector dimension mismatch**: Updating feature extraction without syncing `pgvector_repo.py` will cause database errors
2. **Database not running**: Ensure `docker-compose up -d db` succeeded and PostgreSQL is ready
3. **Image path issues**: `SEARCH_IMAGE_ROOT` points to `data/` subdirectory; ensure images exist
4. **Configuration changes ignored**: Always modify `src/config/setting.py`, not hardcoded values in controllers
5. **Feature order matters**: `FEATURE_ORDER` constant determines extraction order; consistency is important for reproducibility
