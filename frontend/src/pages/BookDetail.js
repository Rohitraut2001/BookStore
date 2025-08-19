import React, { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { BookOpen, Star } from "lucide-react";
import { useCart } from "../contexts/CartContext";
import axios from "axios";

const BookDetail = () => {
  const { id } = useParams();
  const [book, setBook] = useState(null);
  const [loading, setLoading] = useState(true);
  const { addToCart } = useCart();

  useEffect(() => {
    const fetchBook = async () => {
      try {
        const response = await axios.get(`/api/books/${id}/`);
        setBook(response.data);
      } catch (error) {
        console.error("Error fetching book:", error);
      } finally {
        setLoading(false);
      }
    };
    fetchBook();
  }, [id]);

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <p className="text-gray-600">Loading book details...</p>
      </div>
    );
  }

  if (!book) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <p className="text-red-600">Book not found.</p>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 py-12">
      <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 grid md:grid-cols-2 gap-8">
        {/* Cover */}
        <div className="bg-white rounded-lg shadow-sm p-6">
          {book.cover_image ? (
            <img
              src={book.cover_image}
              alt={book.title}
              className="w-full h-auto object-cover rounded-lg"
            />
          ) : (
            <div className="w-full h-96 flex items-center justify-center bg-gradient-to-br from-primary-100 to-primary-200 rounded-lg">
              <BookOpen className="h-20 w-20 text-primary-600" />
            </div>
          )}
        </div>

        {/* Info */}
        <div className="bg-white rounded-lg shadow-sm p-6 flex flex-col justify-between">
          <div>
            <h1 className="text-3xl font-bold text-gray-900 mb-2">{book.title}</h1>
            <p className="text-gray-600 mb-4">by {book.author?.name || "Unknown Author"}</p>

            <div className="flex items-center space-x-2 mb-4">
              <Star className="h-5 w-5 text-yellow-400 fill-current" />
              <span className="text-gray-700">
                {book.average_rating ? `${book.average_rating}/5` : "No ratings"}
              </span>
            </div>

            <p className="text-gray-700 mb-6">{book.description}</p>
            <p className="text-2xl font-bold text-primary-600 mb-6">${book.price}</p>
          </div>

          <button
            onClick={() => addToCart(book)}
            disabled={book.stock_quantity <= 0}
            className="btn-primary disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {book.stock_quantity > 0 ? "Add to Cart" : "Out of Stock"}
          </button>
        </div>
      </div>
    </div>
  );
};

export default BookDetail;
