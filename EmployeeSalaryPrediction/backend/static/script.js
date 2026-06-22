// CSV Upload

function uploadCSV(){


let file =
document.getElementById("csvFile").files[0];



if(!file){

alert("Please select CSV file");

return;

}



document.getElementById("fileName").innerText =
"Selected File: " + file.name;



let reader = new FileReader();



reader.onload = function(e){


let rows = e.target.result
.trim()
.split(/\r?\n/)
.map(row => row.split(","));



document.getElementById("employeeCount").innerText =
rows.length - 1;



document.getElementById("columnCount").innerText =
rows[0].length;



let table =
document.getElementById("dataTable");


table.innerHTML="";



rows.slice(0,6).forEach(row=>{


let tr=document.createElement("tr");



row.forEach(cell=>{


let td=document.createElement("td");

td.innerText=cell;

tr.appendChild(td);


});


table.appendChild(tr);



});


};



reader.readAsText(file);


}





// Salary Prediction


function predictSalary(){


let data = {


Age:
document.getElementById("age").value,


Experience:
document.getElementById("experience").value,


Education:
document.getElementById("education").value,


Department:
document.getElementById("department").value,


JobRole:
document.getElementById("role").value,


Location:
document.getElementById("location").value


};



fetch("/predict",{


method:"POST",


headers:{

"Content-Type":"application/json"

},


body:JSON.stringify(data)


})


.then(response=>response.json())


.then(result=>{


console.log(result);



if(result.error){


alert(result.error);

return;


}



document.getElementById("salaryResult").innerHTML =

"Predicted Salary: ₹ "
+
Number(result.salary).toLocaleString();



})


.catch(error=>{


console.log(error);

alert("Prediction failed");


});


}