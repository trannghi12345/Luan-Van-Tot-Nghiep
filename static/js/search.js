document.getElementById("search-form").addEventListener("submit", async function(event) {
    event.preventDefault(); // Ngăn chặn hành vi mặc đ��nh của form

    let input = document.getElementById("input-search").value;
    console.log(typeof input)
    console.log(input)
    
   
    try {
    const response = await fetch("http://127.0.0.1:8000/search", 
        {
            method: "POST",
            headers: {
                "Content-Type": "application/x-www-form-urlencoded",
            },
            body: new URLSearchParams({
                input_key: input,
            }),
        });
    if (!response.ok) {
        const errorMessage = await response.json();
        //alert("Error: " + errorMessage.detail);
        window.location.href = "/search_page";
        // return;
    }

    const result_temp = JSON.parse(localStorage.getItem("product_list"))
    if (result_temp && result_temp.length > 0) {
    localStorage.removeItem("product_list");
     }

    const result_data = await response.json();
    console.log(result_data)


    localStorage.setItem("product_list_data", JSON.stringify(result_data));
    console.log(result_data)
    //console.log("product_list")


    window.location.href = "/search_page";
    console.log("hehe")
    }
    catch (error) {
    console.error("Error:", error);
    alert("Error: " + error);
    }

   })