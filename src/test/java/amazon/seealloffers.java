package amazon;

import org.openqa.selenium.By;
import org.testng.Assert;
import org.testng.annotations.Test;

public class seealloffers extends basetest{
	
	@Test
	public void clickseealloffers() {
		
		//driver.findElement(By.xpath("(//span[text()='See all offers'])[4]")).click();
		//sibling based xpath from ruto 
		//driver.findElement(By.xpath("//div[contains(@class,'2cH0y')]/descendant::span[@class='a-truncate-cut']")).click();
		//String title = driver.getTitle();
		//System.out.println("page title "+ title);

		//String expectedTitle = "Amazon.in: Electronics Unmissable deals: Electronics";
		//Assert.assertEquals(title, expectedTitle, "Page title does not match!");
		driver.findElement(By.xpath("//div[@class='buttons']/descendant::button[text()='Register']")).click();
	}

}
