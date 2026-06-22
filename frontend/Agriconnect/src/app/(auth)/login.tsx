import { useRouter } from "expo-router";
import { useState }  from 'react';
import {Text, View, KeyboardAvoidingView, TextInput, Platform, Pressable, ActivityIndicator } from "react-native";
import AsyncStorage from '@react-native-async-storage/async-storage';
import config from "../../../config"





export default function Login() {

  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] =useState ('')

  const handle = async () => {
    if (!username|| !password) {
      setError('Please fill in all the fields')
      return
    }

    setLoading(true)
    setError("")

    try {
      const response = await fetch(`${config.BASE_URL}/api/accounts/login`, {
        method: `POST`,
        headers:{'Content-Type' : 'application/json' },
        body: JSON.stringify({username, password})
      })

      const data = await response.json()

      if (response.ok) {
        await AsyncStorage.setItem('access', data.access)
        await AsyncStorage.setItem('refresh', data.refresh)

        router.replace("/(app)/home")
      } else{
        setError(data.detail || 'Invalid username or password')
      }
     
      } catch (err) {
        setError('Network Error. Check Your connection.')
    }   finally {
        setLoading(false)
      }
  };

  const router = useRouter();
  return (
   
    <KeyboardAvoidingView
    style={{
      flex: 1,
      alignContent: 'center',
      justifyContent: 'center',
      backgroundColor: '#cbebcc'

    }}
    behavior={Platform.OS === "ios" ? "padding": "height"}
    keyboardVerticalOffset={60}
    >
      <View>
         <Text
        style={{
          color: "#000",
          alignSelf: 'center',
          marginBottom: 60,
          fontSize: 28,
          fontWeight: "bold"
           
        }}
        >
          Agriconnect
        </Text>
      </View>
      <View
       style={{
        alignContent: 'center',
        justifyContent: 'center',
        borderColor: 'white',
        borderWidth: 1,
        borderRadius:20,
        height: "55%",
        width: "90%",
        alignSelf: 'center',
        gap: 20,
        shadowColor:"#000",
        shadowOffset:{width: 0, height: 2},
        shadowOpacity:0.25,
        shadowRadius:3.84,

        

       }}
       >
       
        <Text style={{alignSelf: 'center', fontSize: 26, fontWeight: "bold"}}>Welcome back</Text>
        <Text style={{alignSelf: 'center', fontSize: 17}}>Sign in to your account</Text>
        <Text style={{ fontWeight: "bold", marginLeft: 12}}>Email Adress</Text>
        <TextInput
        placeholder="enter your username"
        value={username}
        onChangeText={setUsername}
        autoCapitalize="none"
        autoCorrect={false}
        style={{
          borderColor: 'white',
          borderWidth: 1,
          borderRadius: 10,
          width: "95%",
          alignSelf: 'center'
        }}
        />
        <Text style={{ fontWeight: "bold", marginLeft: 12}}>Password</Text>
          <TextInput
        placeholder="enter password"
        value={password}
        onChangeText={setPassword}
        secureTextEntry
        style={{
          borderColor: 'white',
          borderWidth: 1,
          borderRadius: 10,
          width: "95%",
          alignSelf: 'center'
        }}
        />
        <Pressable
        onPress={handle}
        disabled={loading}
        style ={{ 
          backgroundColor: "green",
          height: 40,
          width: "95%",
          alignSelf: 'center',
          borderRadius: 10,
          alignItems: 'center',
          justifyContent: 'center'
        }}
        >
          {loading? (<ActivityIndicator color="#fff"/>
          )
          : (
          <Text style={{color: "white", fontSize: 20, fontWeight: "bold"}}>Sign In</Text>
          )}
          </Pressable>
        {error ? (
          <Text style={{ color: "red", alignSelf: "center" }}>{error}</Text>
        ) : null}
       
            
        <Text style={{
          alignSelf: 'center'
        }}>don't have an account 
          <Text
          onPress={() => router.push("/(auth)/signup") }
        style={{
          color: "green"
        }}
        >sign Up</Text> </Text>
      </View>
    </KeyboardAvoidingView>
  );
}
