import { Text, TextInput, View, Pressable, KeyboardAvoidingView, Platform, ScrollView} from "react-native"
import { useRouter } from "expo-router"


export default function SignUp(){
  return(
    <KeyboardAvoidingView
    style={{
      flex: 1,
      backgroundColor: '#cbebcc'

    }}
    behavior={Platform.OS === "ios" ? "padding": "height"}
    keyboardVerticalOffset={60}
    >
      <ScrollView
      >
        <View><Text 
      style={{
          color: "#000",
          alignSelf: 'center',
          marginBottom: 60,
          fontSize: 28,
          fontWeight: "bold"
           
        }}
      >AgriConnect</Text></View>
      <View 
      style={{
        shadowColor:"#000",
        shadowOffset:{width: 0, height: 2},
        shadowOpacity:0.25,
        shadowRadius:3.84,
        borderColor: "white",
        borderWidth: 1,
        width: "90%",
        borderRadius:20,
        alignSelf: 'center'
      }}>
        <Text style={{alignSelf: 'center', fontSize: 26, fontWeight: "bold"}}>Create your account</Text>
        <Text style={{alignSelf: 'center', fontSize: 17}}>join the agricultural community today</Text>
      <Text style={{ fontWeight: "bold", marginLeft: 12}}>Full Name</Text>
      <TextInput
      placeholder="your name"
      style={{
        borderColor: "#fff",
        borderWidth: 1,
        borderRadius: 10,
        marginBottom: 20,
         width: "95%",
        alignSelf: 'center'
      }}
      />
       <Text style={{ fontWeight: "bold", marginLeft: 12}}>Email Adress</Text>
      <TextInput
      placeholder="your email@gmail.com"
      style={{
        borderColor: "#fff",
        borderWidth: 1,
        borderRadius: 10,
        marginBottom: 20,
         width: "95%",
        alignSelf: 'center'
      }}
      /> <Text style={{ fontWeight: "bold", marginLeft: 12}}>Phone Number</Text>
      <TextInput
      placeholder="+2547000000"
      keyboardType="numeric"
      style={{
        borderColor: "#fff",
        borderWidth: 1,
        borderRadius: 10,
        marginBottom: 20,
         width: "95%",
        alignSelf: 'center'
      }}
      /> <Text style={{ fontWeight: "bold", marginLeft: 12}}>Location</Text>
      <TextInput
      placeholder="town, county"
      style={{
        borderColor: "#fff",
        borderWidth: 1,
        borderRadius: 10,
        marginBottom: 20,
         width: "95%",
        alignSelf: 'center'
      }}
      /> <Text style={{ fontWeight: "bold", marginLeft: 12}}>Password</Text>
      <TextInput
      placeholder="your password"
      secureTextEntry={true}
      style={{
        borderColor: "#fff",
        borderWidth: 1,
        borderRadius: 10,
        marginBottom: 20,
         width: "95%",
        alignSelf: 'center'
      }}
      /> <Text style={{ fontWeight: "bold", marginLeft: 12}}>Confirm Password</Text>
      <TextInput
      placeholder="confirm your password"
      secureTextEntry={true}
      style={{
        borderColor: "#fff",
        borderWidth: 1,
        borderRadius: 10,
        marginBottom: 20,
        width: "95%",
        alignSelf: 'center'
      }}
      />
      </View>
      </ScrollView>
    </KeyboardAvoidingView>
  );
}