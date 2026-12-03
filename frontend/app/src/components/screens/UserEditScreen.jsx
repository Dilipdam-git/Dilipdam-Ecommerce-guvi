import React, { useState, useEffect } from 'react'
import { Button, Form } from 'react-bootstrap'
import {  Link,useNavigate,useParams } from "react-router-dom";
import { useDispatch, useSelector } from 'react-redux'
import Message from '../Message'
import Loader from '../Loader'
import FormContainer from '../FormContainer';
import { USER_UPDATE_RESET } from '../../constants/userConstants';
import { updateUser,getUserDetails } from '../../actions/userAction';

function UserEditScreen({params}) {
    const { id } = useParams();
    const dispatch = useDispatch()
    const navigate =useNavigate();
    const [ message,setMessage] = useState(""); 
    const handleClose = () => setMessage(false);
    //  const [name, setName] = useState('')
    const [first_name, setFname] = useState('')
    // const [lname, setLname] = useState('')
    const [email, setEmail] = useState('')
    const [isAdmin, setIsAdmin] = useState(false)


//    const userLogin = useSelector(state => state.userLogin)
//    const { userInfo } = userLogin

    const userDetails = useSelector(state => state.userDetails)
    const { error, loading, user } = userDetails

    const userUpdate = useSelector(state => state.userUpdate)
    const { error: errorUpdate, loading: loadingUpdate, success: successUpdate } = userUpdate

    // useEffect(() => {
    //     console.log(user)
    //     if (successUpdate) {
    //         dispatch({ type: USER_UPDATE_RESET })
    //         navigate('/admin/userlist')
    //     } else {

    //         if (!user && user._id !== Number(id)) {
    //             dispatch(getUserDetails(id))
    //         } else {
    //             setName(user.name)
    //             setEmail(user.email)
    //             setIsAdmin(user.isAdmin)
    //         }
    //     }


    // }, [dispatch, userInfo,user,successUpdate,id])

// 1. Fetch user details
// useEffect(() => {
//     if (!user || user._id !==Number(id)) {
//     dispatch(getUserDetails(id))
//     }
// }, [dispatch, id,user])
// 2. Populate form fields
// useEffect(() => {
//     if (user && user._id === Number(id)) {
//         setFname(user.first_name)
//         setEmail(user.email)
//     }
// }, [user, id])
  // Fetch user details
// useEffect(() => {
//     if (!user || user._id !== Number(id)) {
//         if (!loading) {
//             dispatch(getUserDetails(id))
//         }
//     }
// }, [dispatch, id, user, loading])

// // Populate form fields
// useEffect(() => {
//     if (user && user._id === Number(id)) {
//         setFname(user.first_name || '')
//         setLname(user.last_name || '')
//         setEmail(user.email || '')
//         setIsAdmin(user.isAdmin || false)
//     }
// }, [user, id])

// // Handle successful update
// useEffect(() => {
//     if (successUpdate) {
//         dispatch({ type: USER_UPDATE_RESET })
//         navigate('/admin/userlist')
//     }
// }, [dispatch, successUpdate, navigate])


//     const submitHandler = (e) => {
//         e.preventDefault()
//         dispatch(updateUser({ _id: user._id, fname,lname, email, isAdmin }))
//     }

useEffect(() => {
    if (successUpdate) {
        dispatch({ type: USER_UPDATE_RESET })
        navigate('/admin/userlist')

    } else if (!user || !user._id || user._id !== Number(id)) {

        if (!loading) {
            dispatch(getUserDetails(id))
        }

    } else {
        setFname(user.first_name)
        setEmail(user.email)
        setIsAdmin(user.isAdmin)
    }

}, [dispatch, user, successUpdate, id, loading, navigate])

    const submitHandler = (e) => {
        e.preventDefault()
        dispatch(updateUser({ _id: user._id, first_name, email, isAdmin }))
    }

  return (
 <>
 <br />
  

 <div>
            <Link to='/admin/userlist'>
                Go Back
            </Link>

            <FormContainer>
                <h1>Edit User</h1>
                {loadingUpdate && <Loader />}
                {errorUpdate && <Message variant='danger'  onClose={handleClose}>{errorUpdate}</Message>}

                {loading ? <Loader /> : error ? <Message variant='danger' onClose={handleClose}>{error}</Message>
                    : (
                        <Form onSubmit={submitHandler}>

                            <Form.Group controlId='name'>
                                <Form.Label>Name</Form.Label>
                                <Form.Control

                                    type='name'
                                    placeholder='Enter name'
                                    value={first_name}
                                    onChange={(e) => setFname(e.target.value)}
                                >
                                </Form.Control>
                            </Form.Group>

                            <Form.Group controlId='email'>
                                <Form.Label>Email Address</Form.Label>
                                <Form.Control
                                    type='email'
                                    placeholder='Enter Email'
                                    value={email}
                                    onChange={(e) => setEmail(e.target.value)}
                                >
                                </Form.Control>
                            </Form.Group>

                            <Form.Group controlId='isadmin'>
                                <Form.Check
                                    type='checkbox'
                                    label='Is Admin'
                                    checked={isAdmin}
                                    onChange={(e) => setIsAdmin(e.target.checked)}
                                >
                                </Form.Check>
                            </Form.Group>

                            <Button type='submit' variant='primary'>
                                Update
                        </Button>

                        </Form>
                    )}

            </FormContainer >
        </div>




  
 </>
  )
}

export default UserEditScreen