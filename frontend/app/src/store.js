import {createStore,combineReducers,applyMiddleware} from 'redux';
import {thunk} from 'redux-thunk'
import {composeWithDevTools} from 'redux-devtools-extension';
import { productDetailsReducers,productListReducers } from './reducers/productReducers'; 
import   {userSignupReducers,userLoginReducers,userListReducer,userDeleteReducer,userUpdateReducer,userDetailsReducer,userUpdateProfileReducer} from './reducers/userReducers';
import { cartReducers } from './reducers/cartReducers';
import { orderCreateReducer,orderDetailsReducer,orderDeliverReducer,orderListReducers,orderListMyReducer
} from './reducers/orderReducers';
import {productCreateReducers,productUpdateReducers,
    productDeleteReducers} from './reducers/productReducers'
const reducer=combineReducers({

    userLogin:userLoginReducers,
    userSignup:userSignupReducers,
    productsList:productListReducers,
    productDetails:productDetailsReducers,
    cart:cartReducers,
    orderCreate:orderCreateReducer,
    orderDetails:orderDetailsReducer,
    orderDeliver:orderDeliverReducer,

    // admin
    productCreate:productCreateReducers,
    productUpdate:productUpdateReducers,
    productDelete:productDeleteReducers,
    orderList:orderListReducers,
    userList:userListReducer,
    userDelete:userDeleteReducer,
    userUpdate:userUpdateReducer,
    userDetails:userDetailsReducer,
    userUpdateProfile:userUpdateProfileReducer,
    orderMyList:orderListMyReducer,



})

const userInfoFromStorage=localStorage.getItem('userInfo')?
JSON.parse(localStorage.getItem('userInfo')):null

const cartItemsFromStorage = localStorage.getItem('cartItems')?
JSON.parse(localStorage.getItem('cartItems')):[]


const shippingAddressFromStorage=localStorage.getItem('shippingAddress')?
JSON.parse(localStorage.getItem('shippingAddress')):{}



const initialState={
    cart:{cartItems:cartItemsFromStorage,shippingAddress:shippingAddressFromStorage},
    userLogin:{userInfo:userInfoFromStorage}
}
const middleware=[thunk]
const store = createStore(reducer,initialState,composeWithDevTools(applyMiddleware(...middleware)))


export default store;