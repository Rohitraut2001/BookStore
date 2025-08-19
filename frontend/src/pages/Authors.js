import React, { useEffect, useState } from "react";
import axios from "axios";
import { Users } from "lucide-react";

const Authors = () => {
  const [authors, setAuthors] = useState([]);

  useEffect(() => {
    const fetchAuthors = async () => {
      try {
        const response = await axios.get("/api/authors/");
        const data = response.data;

        if (Array.isArray(data)) {
          setAuthors(data);
        } else if (Array.isArray(data.results)) {
          setAuthors(data.results);
        } else {
          setAuthors([]);
        }
      } catch (error) {
        console.error("Error fetching authors:", error);
        setAuthors([]);
      }
    };
    fetchAuthors();
  }, []);

  return (
    <div className="min-h-screen bg-gray-50 py-12">
      <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-8">Authors</h1>
        {Array.isArray(authors) && authors.length > 0 ? (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {authors.map((author) => (
              <div key={author.id} className="card p-6 flex items-center gap-4">
                <Users className="h-10 w-10 text-primary-600" />
                <div>
                  <h2 className="text-xl font-semibold text-gray-900">{author.name}</h2>
                  <p className="text-gray-600">{author.bio || "No bio available."}</p>
                </div>
              </div>
            ))}
          </div>
        ) : (
          <p className="text-gray-600">No authors found.</p>
        )}
      </div>
    </div>
  );
};

export default Authors;
