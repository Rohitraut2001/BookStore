import React, { useEffect, useState } from "react";
import axios from "axios";
import { BookOpen } from "lucide-react";

const Categories = () => {
  const [categories, setCategories] = useState([]);

  useEffect(() => {
    const fetchCategories = async () => {
      try {
        const response = await axios.get("/api/categories/");
        const data = response.data;

        // handle both array and paginated object
        if (Array.isArray(data)) {
          setCategories(data);
        } else if (Array.isArray(data.results)) {
          setCategories(data.results);
        } else {
          setCategories([]);
        }
      } catch (error) {
        console.error("Error fetching categories:", error);
        setCategories([]);
      }
    };
    fetchCategories();
  }, []);

  return (
    <div className="min-h-screen bg-gray-50 py-12">
      <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-8">Categories</h1>
        {Array.isArray(categories) && categories.length > 0 ? (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
            {categories.map((category) => (
              <div key={category.id} className="card p-6 flex flex-col items-center text-center">
                <BookOpen className="h-10 w-10 text-primary-600 mb-3" />
                <h2 className="text-xl font-semibold text-gray-900">{category.name}</h2>
                <p className="text-gray-600">{category.description || "No description."}</p>
              </div>
            ))}
          </div>
        ) : (
          <p className="text-gray-600">No categories available.</p>
        )}
      </div>
    </div>
  );
};

export default Categories;
