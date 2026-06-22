import {Text, View} from "react-native";
import { LinearGradient} from 'expo-linear-gradient';
import { SuspenseFallbackContext } from "expo-router/build/Route";
import { useRouter } from "expo-router";
import { useEffect } from "react";


export default function index (){
    const router = useRouter();
    useEffect(()=> {
        const timer = setTimeout(() =>{
            router.replace("/(auth)/login");
        }, 3000);
      return () => clearTimeout(timer);
    }, [router]);
    
    return(
       <LinearGradient
       colors ={['#347e0f', '#80ad5e']}
       style={{
        flex: 1,
        justifyContent: 'center',
        alignItems: 'center'
       }}
       >
         <View 
         >
            <Text 
            style ={{
                color: 'white',
                fontSize: 30,
                fontWeight: 'bold'
            }}
            >Agriconnect</Text>
        </View>
       </LinearGradient>
    );
}