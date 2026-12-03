import { CART_ADD_ITEM,CART_REMOVE_ITEM,CART_CLEAR_ITEMS ,CART_SAVE_SHIPPING_ADDRESS,CART_SAVE_PAYMENT_METHOD} from "../constants/cartConstants";
import axios from "axios";

export const addToCart = (_id, qty) => async (dispatch, getState) => {
    
    const 
      userInfo= getState().userLogin.userInfo;
      //const token=userInfo.access;

    

    // const selectedId=this.state.chosenId;
    // const dynamicID=2;
     const config = {
      headers: {
    "Content-type": "application/json",
    Authorization : `Bearer ${userInfo.access}`
     },
      };
      console.log("product._id");
      
    
    
    const { data } = await axios.get(`/api/product/${_id}`,

        //    { product: data._id,
        //     name: data.name,
        //     image: data.image,
        //     price: data.price,
        //     stockcount: data.countInStock,
        //     qty,
        //    },
            config

    );
dispatch({
        type: CART_ADD_ITEM,
        payload: {
            product: data._id,
            name: data.name,
            image: data.image,
            price: data.price,
            stockcount: data.countInStock,
            qty:Number(qty),
        },
    });


    localStorage.setItem("cartItems", JSON.stringify(getState().cart.cartItems));
};
export const removeFromCart = (_id) => (dispatch, getState) => {
    dispatch({
        type: CART_REMOVE_ITEM,
        payload: _id,
    });
    localStorage.setItem("cartItems", JSON.stringify(getState().cart.cartItems));
}
export const saveShippingAddress = (data) => (dispatch) => {
    dispatch({
        type: CART_SAVE_SHIPPING_ADDRESS,
        payload: data,
    });
    localStorage.setItem("shippingAddress", JSON.stringify(data));
}

export const savePaymentMethod = (data) => (dispatch) => {
    dispatch({
        type: CART_SAVE_PAYMENT_METHOD,
        payload: data,
    });
    localStorage.setItem("paymentMethod", JSON.stringify(data));
}