

function displayItems(result_data, page,itemsPerPage ) {
  const startIndex = (page - 1) * itemsPerPage;
  const endIndex = page * itemsPerPage;
  const itemsToDisplay = result_data.slice(startIndex, endIndex);
  
  const resultContainer = document.querySelector('.tm-gallery');
  resultContainer.innerHTML = ''; // Clear previous items

  itemsToDisplay.forEach(item => {
    const itemElement = document.createElement('div');
    itemElement.classList.add("col-xl-3", "col-lg-4", "col-md-6", "col-sm-6", "col-12", "mb-5");

    const figureElement = document.createElement("figure");
    figureElement.classList.add("effect-ming", "tm-video-item");

  // Example content (modify based on your data structure)
    const itemImage = document.createElement("img");
    itemImage.src = item.pro_image; // Assuming "pro_image" is the image URL property
    itemImage.alt = "Image";
    itemImage.classList.add("img-fluid");// Assuming "pro_image" is the image URL property

    figureElement.appendChild(itemImage); // Add image to figure

    
  
    figureElement.addEventListener("click", async function () {
        // Gọi API để lấy chi tiết sản phẩm
       //console.log(item.item_id);
       const productId = parseInt(item.pro_id, 10);
       //const productId = parseInt(1);

       //console.log(productId);  // Đảm bảo là số nguyên
       
       const userData1 = JSON.parse(localStorage.getItem("user_data"));

       const userId = parseInt(userData1.user_id, 10);
        

       //console.log(userId);
        
       try {
        const response = await fetch("http://127.0.0.1:8000", {
            method: "POST",
            headers: {
                "Content-Type": "application/x-www-form-urlencoded",
            },
            body: new URLSearchParams({
                item_id: productId,
                user_id: userId,
            }),
        });

        if (!response.ok) {
            const errorData = await response.json();
            // document.getElementById("error-message").textContent = errorData.detail;
            alert("Error: " + errorData.detail) 
            return;
        }

        const productDetail = await response.json();
        //console.log("Product data:", productDetail);

        localStorage.setItem("product_detail", JSON.stringify(productDetail));

        // Chuyển hướng đến trang detail
        window.location.href = "/detail";
        } catch (error) {
        console.error("Đã xảy ra lỗi:", error);
        } 
    });

    const figcaption = document.createElement("figcaption");
    figcaption.classList.add("d-flex", "align-items-center", "justify-content-center");

    
    const title = document.createElement("h2");
    title.textContent = "View more";
    figcaption.appendChild(title);
    

    figureElement.appendChild(figcaption); // Add figcaption to figure
    itemElement.appendChild(figureElement); // Add figure to item container


    const productNameText = document.createElement('div');
    productNameText.classList.add("d-flex", "justify-content-between", "tm-text-gray");
    const productName = document.createElement('span')
    productName.textContent = item.pro_name
    productNameText.appendChild(productName)

    //console.log(item.pro_rating);

    itemElement.appendChild(productNameText);

    resultContainer.appendChild(itemElement);
  });

  // Handle "View More" button visibility
  const viewMoreButton = document.querySelector('#view-more');
  if (endIndex < result_data.length) {
    viewMoreButton.style.display = 'block';
  } else {
    viewMoreButton.style.display = 'none';
  }
}


document.addEventListener("DOMContentLoaded", function() {
  // let result = JSON.parse(localStorage.getItem("product_list"))

  let result_data = JSON.parse(localStorage.getItem("product_list_data"));

  let itemsPerPage = 20;
  let currentPage = 1;
  // console.log(result_data);
  console.log(result_data.product_list)
  // let firstItem = result_data[0];
  //console.log("Phần tử đầu tiên:", firstItem);

  if (result_data.product_list.length > 0) {
    displayItems(result_data.product_list,currentPage,itemsPerPage);


  document.querySelector('#view-more').addEventListener('click', () => {
    currentPage++;
    displayItems(result_data.product_list, currentPage,itemsPerPage);

    if (currentPage > 1) {
      backToFirstButton = document.querySelector('#back-to-first')
      backToFirstButton.style.display = 'block';

      backToFirstButton.addEventListener('click', () => {
        currentPage = currentPage - 1; // Reset to the first page
        displayItems(result_data.product_list, currentPage, itemsPerPage);
    
        // Hide "Back" button when back to the first page
        backToFirstButton.style.display = 'none';
      });
    }
  });
  document.getElementById("summary").textContent = `${result_data.product_list.length} results for "${result_data.product_list[0].key}"`;

  }
  else {
    document.getElementById("summary").textContent = `${result_data.product_list.length} results for "${result_data.key}"`;

  }
  //Load the first page

})

//Handle View More button click


