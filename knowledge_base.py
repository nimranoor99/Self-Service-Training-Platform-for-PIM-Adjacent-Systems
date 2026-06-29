import json
import os
from datetime import datetime
from typing import List, Dict, Optional

class KnowledgeBase:
    def __init__(self, data_file='data/training_data.json'):
        self.data_file = data_file
        self.guides = []
        self.categories = []
        self.load_data()
        
    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                data = json.load(f)
                self.guides = data.get('guides', [])
                self.categories = data.get('categories', [])
        else:
            self.initialize_sample_data()
    
    def initialize_sample_data(self):
        self.categories = [
            "PIM Basics", "Data Entry", "Product Classification", 
            "Attribute Management", "System Integration", 
            "Reporting & Analytics", "Troubleshooting"
        ]
        
        self.guides = [
            {
                "id": "G001",
                "title": "PIM System Overview",
                "category": "PIM Basics",
                "difficulty": "Beginner",
                "time_to_complete": "15 min",
                "steps": ["Login to PIM system", "Navigate to dashboard", "Understand main sections", "Access product catalog"],
                "tags": ["onboarding", "basics"],
                "created_date": "2026-06-01",
                "support_tickets_reduced": 15,
                "views": 247
            },
            {
                "id": "G002",
                "title": "Adding New Products",
                "category": "Data Entry",
                "difficulty": "Beginner",
                "time_to_complete": "20 min",
                "steps": ["Click 'Add Product' button", "Enter basic product information", "Upload product images", "Set pricing", "Save and publish"],
                "tags": ["data-entry", "products"],
                "created_date": "2026-06-02",
                "support_tickets_reduced": 25,
                "views": 189
            },
            {
                "id": "G003",
                "title": "Bulk Data Import",
                "category": "Data Entry",
                "difficulty": "Intermediate",
                "time_to_complete": "30 min",
                "steps": ["Prepare CSV template", "Map columns to PIM fields", "Validate data", "Run import", "Review results"],
                "tags": ["bulk-upload", "data-entry"],
                "created_date": "2026-06-03",
                "support_tickets_reduced": 35,
                "views": 156
            },
            {
                "id": "G004",
                "title": "Product Classification Setup",
                "category": "Product Classification",
                "difficulty": "Intermediate",
                "time_to_complete": "25 min",
                "steps": ["Access classification settings", "Create category hierarchy", "Assign attributes", "Set validation rules", "Test classification"],
                "tags": ["classification", "categories"],
                "created_date": "2026-06-04",
                "support_tickets_reduced": 20,
                "views": 134
            },
            {
                "id": "G005",
                "title": "Attribute Management",
                "category": "Attribute Management",
                "difficulty": "Advanced",
                "time_to_complete": "35 min",
                "steps": ["View all attributes", "Create custom attributes", "Set attribute properties", "Apply to products", "Validate values"],
                "tags": ["attributes", "metadata"],
                "created_date": "2026-06-05",
                "support_tickets_reduced": 28,
                "views": 112
            },
            {
                "id": "G006",
                "title": "PIM-ERP Integration",
                "category": "System Integration",
                "difficulty": "Advanced",
                "time_to_complete": "40 min",
                "steps": ["Configure API connection", "Set up data mapping", "Configure sync", "Test integration", "Monitor sync"],
                "tags": ["integration", "erp", "api"],
                "created_date": "2026-06-06",
                "support_tickets_reduced": 40,
                "views": 98
            },
            {
                "id": "G007",
                "title": "Creating Custom Reports",
                "category": "Reporting & Analytics",
                "difficulty": "Intermediate",
                "time_to_complete": "30 min",
                "steps": ["Access report builder", "Select data sources", "Choose metrics", "Set filters", "Save reports"],
                "tags": ["reports", "analytics"],
                "created_date": "2026-06-07",
                "support_tickets_reduced": 22,
                "views": 145
            },
            {
                "id": "G008",
                "title": "Troubleshooting Guide",
                "category": "Troubleshooting",
                "difficulty": "Beginner",
                "time_to_complete": "15 min",
                "steps": ["Check system status", "Review error messages", "Common fixes", "When to contact support", "Escalation process"],
                "tags": ["troubleshooting", "support"],
                "created_date": "2026-06-08",
                "support_tickets_reduced": 30,
                "views": 210
            },
            {
                "id": "G009",
                "title": "PIM Data Quality Best Practices",
                "category": "PIM Basics",
                "difficulty": "Intermediate",
                "time_to_complete": "20 min",
                "steps": ["Understand data quality standards", "Implement validation rules", "Regular audits", "Clean data strategies", "Monitor metrics"],
                "tags": ["data-quality", "best-practices"],
                "created_date": "2026-06-09",
                "support_tickets_reduced": 18,
                "views": 167
            },
            {
                "id": "G010",
                "title": "Product Workflow Management",
                "category": "Data Entry",
                "difficulty": "Intermediate",
                "time_to_complete": "25 min",
                "steps": ["Understand workflow stages", "Create workflow rules", "Assign approvals", "Monitor progress", "Handle exceptions"],
                "tags": ["workflow", "approvals"],
                "created_date": "2026-06-10",
                "support_tickets_reduced": 20,
                "views": 134
            }
        ]
        
        # Generate additional guides to reach 25+
        additional = [
            {"id": "G011", "title": "Data Validation Rules", "category": "Data Entry", "difficulty": "Intermediate", "time_to_complete": "25 min", "steps": ["Access validation rules", "Create custom rules", "Test validation", "Apply to products"], "tags": ["validation", "data-quality"], "created_date": "2026-06-11", "support_tickets_reduced": 15, "views": 89},
            {"id": "G012", "title": "PIM Inventory Management", "category": "PIM Basics", "difficulty": "Beginner", "time_to_complete": "20 min", "steps": ["View inventory status", "Update stock levels", "Set reorder points", "Track changes"], "tags": ["inventory", "stock"], "created_date": "2026-06-12", "support_tickets_reduced": 18, "views": 156},
            {"id": "G013", "title": "Multi-language Content", "category": "Attribute Management", "difficulty": "Advanced", "time_to_complete": "30 min", "steps": ["Enable multi-language", "Add translations", "Preview content", "Publish languages"], "tags": ["translations", "localization"], "created_date": "2026-06-13", "support_tickets_reduced": 25, "views": 67},
            {"id": "G014", "title": "Digital Asset Management", "category": "Attribute Management", "difficulty": "Intermediate", "time_to_complete": "25 min", "steps": ["Upload assets", "Organize folders", "Tag assets", "Link to products"], "tags": ["assets", "media"], "created_date": "2026-06-14", "support_tickets_reduced": 20, "views": 112},
            {"id": "G015", "title": "PIM API Guide", "category": "System Integration", "difficulty": "Advanced", "time_to_complete": "35 min", "steps": ["Get API credentials", "Understand endpoints", "Test API calls", "Implement API"], "tags": ["api", "developer"], "created_date": "2026-06-15", "support_tickets_reduced": 30, "views": 45},
            {"id": "G016", "title": "Data Export Guide", "category": "Reporting & Analytics", "difficulty": "Beginner", "time_to_complete": "15 min", "steps": ["Choose export format", "Select data fields", "Run export", "Download data"], "tags": ["export", "download"], "created_date": "2026-06-16", "support_tickets_reduced": 12, "views": 178},
            {"id": "G017", "title": "PIM Security Basics", "category": "PIM Basics", "difficulty": "Beginner", "time_to_complete": "15 min", "steps": ["Understand roles", "Set permissions", "Manage users", "Security audit"], "tags": ["security", "roles"], "created_date": "2026-06-17", "support_tickets_reduced": 20, "views": 134},
            {"id": "G018", "title": "Product Variants Setup", "category": "Data Entry", "difficulty": "Intermediate", "time_to_complete": "25 min", "steps": ["Create product family", "Add variant attributes", "Generate variants", "Manage variants"], "tags": ["variants", "sku"], "created_date": "2026-06-18", "support_tickets_reduced": 22, "views": 89},
            {"id": "G019", "title": "PIM-DAM Integration", "category": "System Integration", "difficulty": "Advanced", "time_to_complete": "30 min", "steps": ["Configure DAM connection", "Map assets", "Sync data", "Monitor integration"], "tags": ["dam", "integration"], "created_date": "2026-06-19", "support_tickets_reduced": 35, "views": 56},
            {"id": "G020", "title": "Dashboard Customization", "category": "Reporting & Analytics", "difficulty": "Intermediate", "time_to_complete": "20 min", "steps": ["Access dashboard settings", "Add widgets", "Arrange layout", "Save dashboard"], "tags": ["dashboard", "widgets"], "created_date": "2026-06-20", "support_tickets_reduced": 15, "views": 123},
            {"id": "G021", "title": "Error Log Analysis", "category": "Troubleshooting", "difficulty": "Intermediate", "time_to_complete": "20 min", "steps": ["Access error logs", "Understand error codes", "Common fixes", "Report issues"], "tags": ["errors", "logging"], "created_date": "2026-06-21", "support_tickets_reduced": 25, "views": 89},
            {"id": "G022", "title": "PIM-to-PIM Integration", "category": "System Integration", "difficulty": "Advanced", "time_to_complete": "35 min", "steps": ["Configure PIM connection", "Set sync rules", "Test integration", "Monitor sync"], "tags": ["integration", "data-sync"], "created_date": "2026-06-22", "support_tickets_reduced": 40, "views": 45},
            {"id": "G023", "title": "Product Pricing Guide", "category": "Data Entry", "difficulty": "Beginner", "time_to_complete": "15 min", "steps": ["Set base prices", "Configure discounts", "Set pricing rules", "Apply to products"], "tags": ["pricing", "discounts"], "created_date": "2026-06-23", "support_tickets_reduced": 15, "views": 145},
            {"id": "G024", "title": "PIM System Monitoring", "category": "PIM Basics", "difficulty": "Intermediate", "time_to_complete": "20 min", "steps": ["Monitor system health", "Check performance metrics", "Review usage logs", "Optimize"], "tags": ["monitoring", "performance"], "created_date": "2026-06-24", "support_tickets_reduced": 18, "views": 78},
            {"id": "G025", "title": "User Management Guide", "category": "PIM Basics", "difficulty": "Beginner", "time_to_complete": "20 min", "steps": ["Create user accounts", "Assign roles", "Set permissions", "Manage access"], "tags": ["users", "access-control"], "created_date": "2026-06-25", "support_tickets_reduced": 20, "views": 134}
        ]
        
        self.guides.extend(additional)
        self.save_data()
    
    def save_data(self):
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, 'w') as f:
            json.dump({'guides': self.guides, 'categories': self.categories}, f, indent=2)
    
    def get_all_guides(self):
        return self.guides
    
    def get_guide_by_id(self, guide_id):
        for guide in self.guides:
            if guide['id'] == guide_id:
                return guide
        return None
    
    def search_guides(self, query):
        query = query.lower()
        results = []
        for guide in self.guides:
            if (query in guide['title'].lower() or 
                query in guide['category'].lower() or
                any(query in tag.lower() for tag in guide['tags'])):
                results.append(guide)
        return results
    
    def get_guides_by_category(self, category):
        return [g for g in self.guides if g['category'] == category]
    
    def increment_view(self, guide_id):
        for guide in self.guides:
            if guide['id'] == guide_id:
                guide['views'] = guide.get('views', 0) + 1
                self.save_data()
                break
    
    def get_statistics(self):
        total_guides = len(self.guides)
        total_views = sum(g.get('views', 0) for g in self.guides)
        total_tickets_reduced = sum(g.get('support_tickets_reduced', 0) for g in self.guides)
        improvement = min(35, total_tickets_reduced / 10)
        current_resolution = 60 + improvement
        return {
            'total_guides': total_guides,
            'total_categories': len(self.categories),
            'total_views': total_views,
            'total_tickets_reduced': total_tickets_reduced,
            'first_call_resolution': round(current_resolution, 1),
            'improvement_percentage': round((current_resolution - 60) / 60 * 100, 1)
        }