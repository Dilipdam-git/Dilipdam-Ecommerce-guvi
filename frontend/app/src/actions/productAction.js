 import axios from "axios";
import {
  PRODUCT_LIST_REQUEST,
  PRODUCT_LIST_SUCCESS,
  PRODUCT_LIST_FAIL,
  PRODUCT_DETAILS_REQUEST,
  PRODUCT_DETAILS_SUCCESS,
  PRODUCT_DETAILS_FAIL,
  
  PRODUCT_DELETE_REQUEST,
  PRODUCT_DELETE_SUCCESS,
  PRODUCT_DELETE_FAIL,

  PRODUCT_CREATE_REQUEST,
  PRODUCT_CREATE_SUCCESS,
  PRODUCT_CREATE_FAIL,
  PRODUCT_CREATE_RESET,

  PRODUCT_UPDATE_REQUEST,
  PRODUCT_UPDATE_SUCCESS,
  PRODUCT_UPDATE_FAIL,
  PRODUCT_UPDATE_RESET,


} from "../constants/productConstants";


export const listProducts = () => async (dispatch) => {
  try {
    dispatch({ type: PRODUCT_LIST_REQUEST });
      const config={
            
        headers:{
        'Content-type':'application/json',
      //    Authorization : `Bearer ${listProducts.token}`
                }
        }
    const { data } = await axios.get(`/api/products/`)

    dispatch({
      type: PRODUCT_LIST_SUCCESS,
      payload: data,
    });
  } 
  catch (error) {
    dispatch({
      type: PRODUCT_LIST_FAIL,
      payload:error.response && error.response.data.detail ? error.response.data.detail:error.message,
    });
  }
};

export const listProductDetails = (_id) => async (dispatch,getState) => {
  
  try {
    dispatch({ type: PRODUCT_DETAILS_REQUEST });
   // const userInfo=getState().userLogin.userInfo;
   // const token=userInfo.access;
    const config = {
      headers: {
    "Content-type": "application/json",
    // Authorization : `Bearer ${token}`
     },
      };
      console.log("Received ID:", _id);
      const url = `/api/product/${_id}/`;

console.log("Request URL:", url);
    const { data } = await axios.get(url,config);
    dispatch({
      type: PRODUCT_DETAILS_SUCCESS,
      payload: data,
    });
  } catch (error) {
    dispatch({
      type: PRODUCT_DETAILS_FAIL,
      payload:
        error.response && error.response.data.detail
          ? error.response.data.detail
          : error.message,
    });
  }
};

// // PRODUCT DETAILS WITH JWT AUTHENTICATION
// export const listProductDetails = (_id) => async (dispatch, getState) => {

//   try {

//     dispatch({ type: PRODUCT_DETAILS_REQUEST });

//     // Get logged-in user from Redux
//     const userInfo = getState().userLogin?.userInfo;

//     if (!userInfo?.access) {
//       throw new Error("Please login to view product details");
//     }

//     // Bearer token configuration
//     const config = {
//       headers: {
//         "Content-Type": "application/json",
//         Authorization: `Bearer ${userInfo.access}`,
//       },
//     };

//     // Fetch individual product
//     const { data } = await axios.get(
//       `/product/${_id}/`,
//       config
//     );

//     dispatch({
//       type: PRODUCT_DETAILS_SUCCESS,
//       payload: data,
//     });

//   } catch (error) {

//     dispatch({
//       type: PRODUCT_DETAILS_FAIL,
//       payload: error.response?.data?.detail || error.message,
//     });

//   }
// };



// import { createAsyncThunk } from '@reduxjs/toolkit';
// import axios from 'axios';

// const API_URL = 'http://127.0.0.1:8000/api/';

// // Get JWT authentication token
// const getConfig = () => {
//   const userInfo = JSON.parse(
//     localStorage.getItem('userInfo') || '{}'
//   );

//   if (!userInfo.access) {
//     throw new Error('Access token not found. Please login again.');
//   }

//   return {
//     headers: {
//       'Content-Type': 'application/json',
//       Authorization: `Bearer ${userInfo.access}`
//     }
//   };
// };

// // Fetch product list
// export const listProducts = createAsyncThunk(
//   'productList/listProducts',
//   async (_, { rejectWithValue }) => {
//     try {
//       const config = getConfig();

//       const response = await axios.get(
//         `${API_URL}products/`,
//         config
//       );

//       return response.data;

//     } catch (error) {
//       console.error('Product List Error:', error.response?.data);

//       return rejectWithValue(
//         error.response?.data?.detail ||
//         error.message
//       );
//     }
//   }
// );

// // Fetch product details
// export const listProductDetails = createAsyncThunk(
//   'productDetails/listProductDetails',
//   async (id, { rejectWithValue }) => {
//     try {
//       const config = getConfig();

//       const response = await axios.get(
//         `${API_URL}product/${id}/`,
//         config
//       );

//       return response.data;

//     } catch (error) {
//       console.error('Product Details Error:', error.response?.data);

//       return rejectWithValue(
//         error.response?.data?.detail ||
//         error.message
//       );
//     }
//   }
// );
export const createProduct = () => async (dispatch, getState) => {
  try {
    dispatch({
      type: PRODUCT_CREATE_REQUEST,
    });

    const {
      userLogin: { userInfo },
    } = getState();

    const config = {
      headers: {
        "Content-type": "application/json",
        Authorization: `Bearer ${userInfo.access}`,
      },
    };

    const { data } = await axios.post(`/api/products/create/`, {}, config);
    dispatch({
      type: PRODUCT_CREATE_SUCCESS,
      payload: data,
    });
  } catch (error) {
    dispatch({
      type: PRODUCT_CREATE_FAIL,
      payload:
        error.response && error.response.data.detail
          ? error.response.data.detail
          : error.message,
    });
  }
};

export const updateProduct = (product) => async (dispatch, getState) => {
  try {
    dispatch({
      type: PRODUCT_UPDATE_REQUEST,
    });

    const {
      userLogin: { userInfo },
    } = getState();

    const config = {
      headers: {
        "Content-type": "application/json",
        Authorization: `Bearer ${userInfo.token}`,
      },
    };

    const { data } = await axios.put(`/api/products/update/${product._id}/`, product, config);
    dispatch({
      type: PRODUCT_UPDATE_SUCCESS,
      payload: data,
    });
  } catch (error) {
    dispatch({
      type: PRODUCT_UPDATE_FAIL,
      payload:
        error.response && error.response.data.detail
          ? error.response.data.detail
          : error.message,
    });
  }
};

export const deleteProduct = (id) => async (dispatch, getState) => {
  try {
    dispatch({
      type: PRODUCT_DELETE_REQUEST,
    });

    const {
      userLogin: { userInfo },
    } = getState();

    const config = {
      headers: {
        "Content-type": "application/json",
        Authorization: `Bearer ${userInfo.token}`,
      },
    };

    const { data } = await axios.delete(`/api/products/delete/${id}/`, config);
    dispatch({
      type: PRODUCT_DELETE_SUCCESS,
      payload: data,
    });
  } catch (error) {
    dispatch({
      type: PRODUCT_DELETE_FAIL,
      payload:
        error.response && error.response.data.detail
          ? error.response.data.detail
          : error.message,
    });
  }
};
