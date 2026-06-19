import psycopg2
import numpy as np
from pgvector.psycopg2 import register_vector
from datetime import datetime

def get_connection():
    """Kết nối đến PostgreSQL"""
    db_host = 'localhost'
    db_port = '5432'
    db_name = 'vector_db'
    db_user = 'admin'
    db_password = 'admin123456'

    connection = psycopg2.connect(
        host=db_host,
        port=db_port,
        dbname=db_name,
        user=db_user,
        password=db_password
    )
    register_vector(connection)
    return connection

def evaluate_search_accuracy(k=5, metric='l2', feature_type='hog_features'):
    """
    Đánh giá độ chính xác của hệ thống tìm kiếm ảnh
    
    Args:
        k: Số lượng kết quả trả về (top-k)
        metric: 'l2' hoặc 'cosine'
        feature_type: Loại feature vector sử dụng ('hog_features', 'color_histogram', etc.)
    """
    try:
        conn = get_connection()
        cur = conn.cursor()
        
        print("=" * 80)
        print(f"BẮT ĐẦU ĐÁNH GIÁ HỆ THỐNG TÌM KIẾM ẢNH")
        print(f"Thời gian: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Top-K: {k}, Metric: {metric}, Feature: {feature_type}")
        print("=" * 80)
        
        # Lấy tất cả ảnh
        cur.execute(f"""
            SELECT id, {feature_type} 
            FROM vectors 
            ORDER BY id
        """)
        all_images = cur.fetchall()
        
        if not all_images:
            print("❌ Không có dữ liệu trong bảng vectors")
            return None
        
        print(f"Tổng số ảnh: {len(all_images)}\n")
        
        # Debug: kiểm tra lấy được vector không
        sample_img_id, sample_vec = all_images[0]
        print(f"Sample ID: {sample_img_id}")
        print(f"Sample Vector type: {type(sample_vec)}")
        print(f"Sample Vector (first 5 elements): {str(sample_vec)[:100]}...\n")
        
        results_by_class = {}
        invalid_vectors = 0
        
        # Đếm số ảnh theo loài
        class_counts = {}
        for img_id, _ in all_images:
            label = img_id.replace('\\', '/').split('/')[0]
            class_counts[label] = class_counts.get(label, 0) + 1
        
        for idx, (img_id, query_vec) in enumerate(all_images):
            # Trích xuất label từ id (tên thư mục - xử lý cả / và \)
            query_label = img_id.replace('\\', '/').split('/')[0]
            
            # Kiểm tra vector hợp lệ
            if query_vec is None:
                invalid_vectors += 1
                continue
            
            # In tiến độ mỗi 10 ảnh
            if (idx + 1) % 10 == 0:
                print(f"Đã xử lý {idx + 1}/{len(all_images)}...")
            
            # Chọn operator dựa trên metric
            operator = '<->' if metric == 'l2' else '<=>'
            
            # Truy vấn Top-K
            query_sql = f"""
                SELECT id 
                FROM vectors 
                WHERE id != %s 
                ORDER BY {feature_type} {operator} %s 
                LIMIT %s
            """
            try:
                cur.execute(query_sql, (img_id, query_vec, k))
                neighbors = cur.fetchall()
            except Exception as e:
                print(f"Query error for {img_id}: {e}")
                continue
            
            if not neighbors:
                continue
            
            # Tính Precision@K - kiểm tra xem bao nhiêu ảnh trả về có cùng loài
            match_count = 0
            for (neighbor_id,) in neighbors:
                neighbor_label = neighbor_id.replace('\\', '/').split('/')[0]
                if neighbor_label == query_label:
                    match_count += 1
            
            precision = match_count / k
            
            # Tính Recall@K - tổng ảnh cùng loài trừ chính nó
            total_relevant = class_counts.get(query_label, 0) - 1
            recall = match_count / total_relevant if total_relevant > 0 else 0
            
            # Lưu kết quả
            if query_label not in results_by_class:
                results_by_class[query_label] = {
                    'precision': [],
                    'recall': [],
                    'match_counts': [],
                    'count': 0
                }
            results_by_class[query_label]['precision'].append(precision)
            results_by_class[query_label]['recall'].append(recall)
            results_by_class[query_label]['match_counts'].append(match_count)
            results_by_class[query_label]['count'] += 1
        
        if invalid_vectors > 0:
            print(f"Có {invalid_vectors} vector không hợp lệ (None)")
        
        print()
        
        # In kết quả chi tiết
        print("\n" + "=" * 100)
        print(f"{'LOÀI':<15} {'PRECISION@K':<20} {'RECALL@K':<20} {'MATCH TRUNG BÌNH':<20} {'SỐ MẪU':<10}")
        print("=" * 100)
        
        all_precisions = []
        all_recalls = []
        all_match_counts = []
        
        for label in sorted(results_by_class.keys()):
            prec_scores = results_by_class[label]['precision']
            recall_scores = results_by_class[label]['recall']
            match_counts = results_by_class[label]['match_counts']
            
            avg_prec = np.mean(prec_scores)
            avg_recall = np.mean(recall_scores)
            avg_match = np.mean(match_counts)
            
            all_precisions.extend(prec_scores)
            all_recalls.extend(recall_scores)
            all_match_counts.extend(match_counts)
            
            print(f"{label:<15} {avg_prec:<20.4f} {avg_recall:<20.4f} {avg_match:<20.2f} {len(prec_scores):<10}")
        
        print("=" * 100)
        
        # Tổng kết
        overall_precision = np.mean(all_precisions)
        overall_recall = np.mean(all_recalls)
        overall_match = np.mean(all_match_counts)
        f1_score = 2 * (overall_precision * overall_recall) / (overall_precision + overall_recall) if (overall_precision + overall_recall) > 0 else 0
        
        print(f"{'TỔNG CỘNG':<15} {overall_precision:<20.4f} {overall_recall:<20.4f} {overall_match:<20.2f} {len(all_precisions):<10}")
        print("=" * 100)
        
        # In tóm tắt
        print("\n" + "=" * 80)
        print("TÓM TẮT KẾT QUẢ ĐÁNH GIÁ")
        print("=" * 80)
        print(f"Mean Precision@{k}:        {overall_precision:.4f}")
        print(f"Mean Recall@{k}:           {overall_recall:.4f}")
        print(f"F1-Score@{k}:             {f1_score:.4f}")
        print(f"Trung bình ảnh trùng:    {overall_match:.2f}/{k}")
        print(f"Tổng số truy vấn:        {len(all_precisions)}")
        print("=" * 80)
        
        # Tính độ lệch chuẩn
        print(f"\nĐỘ BIẾN ĐỘNG (Standard Deviation)")
        print(f"   Precision Std: {np.std(all_precisions):.4f}")
        print(f"   Recall Std:    {np.std(all_recalls):.4f}")
        
        # Chi tiết theo phân vị
        print(f"\nPHÂN VỊ PRECISION@{k}")
        percentiles = [10, 25, 50, 75, 90, 95]
        for p in percentiles:
            value = np.percentile(all_precisions, p)
            print(f"   P{p}: {value:.4f}")
        
        cur.close()
        conn.close()
        
        return {
            'overall_precision': overall_precision,
            'overall_recall': overall_recall,
            'f1_score': f1_score,
            'results_by_class': results_by_class
        }
        
    except psycopg2.Error as e:
        print(f"Lỗi cơ sở dữ liệu: {e}")
        return None
    except Exception as e:
        print(f"Lỗi: {e}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    # Thử kết nối
    print("Kiểm tra kết nối PostgreSQL...")
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM vectors")
        count = cur.fetchone()[0]
        print(f"Kết nối thành công! Số lượng vectors: {count}\n")
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Không thể kết nối: {e}")
        print("Hãy chắc chắn Docker đang chạy!")
        exit(1)
    
    # Chạy đánh giá với feature_type khác nhau
    print("\n" + "="*80)
    print("ĐÁNH GIÁ VỚI HÀM HASH (HOG Features)")
    print("="*80)
    result_hog = evaluate_search_accuracy(k=5, metric='l2', feature_type='hog_features')
    
    print("\n" + "="*80)
    print("ĐÁNH GIÁ VỚI MẦU MÀU (Color Histogram)")
    print("="*80)
    result_color = evaluate_search_accuracy(k=5, metric='l2', feature_type='color_histogram')
