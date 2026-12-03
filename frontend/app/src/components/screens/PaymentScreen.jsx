import React,{useState,useEffect} from 'react'
import {Form,Button,Col} from 'react-bootstrap'
import { useDispatch,useSelector } from 'react-redux'
import FormContainer from '../FormContainer'
import {Link,useNavigate,useParams,useLocation} from "react-router-dom"
import CheckoutSteps from '../CheckoutSteps'
function PaymentScreen() {
  const navigate = useNavigate();

  const cart = useSelector((state) => state.cart);
  const { shippingAddress } = cart;

  if (!shippingAddress.address) {
    navigate("/shipping");
  }

  const submitHandler=(e)=>{
    e.preventDefault()
    navigate('/placeorder')
  }

  return (
    <div>
      <FormContainer>
        <CheckoutSteps step1 step2 />
        <Form onSubmit={submitHandler}>
          <Form.Group>
          <Form.Label as='legend'>Select Method</Form.Label>
          <Col>
                        <Form.Check
                            type='radio'
                            label='Cash on Delivery'
                            checked
                          
                        >

                        </Form.Check>
                    </Col>
          </Form.Group>
          <Button type='submit' variant='primary'>
                    Continue
                </Button>
        </Form>
      </FormContainer>
    </div>
  );
}

export default PaymentScreen;
