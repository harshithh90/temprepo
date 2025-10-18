package amazon;


import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.edge.EdgeDriver;
import org.testng.annotations.AfterTest;
import org.testng.annotations.BeforeTest;



public class basetest {

	WebDriver driver;

	@BeforeTest
	public void setup() throws InterruptedException {

		String browser = "edge";

		if (browser.equalsIgnoreCase("edge")) {
			System.out.println("launch a edge browser");
			driver = new EdgeDriver();
		} else {
			driver = new ChromeDriver();
		}

		driver.manage().window().maximize();
		//driver.get("https://www.amazon.in/");
		driver.get("https://www.hyrtutorials.com/p/add-padding-to-containers.html" );
		Thread.sleep(5000);


	}

	@AfterTest
	public void teardown() throws Exception {
		Thread.sleep(7000);
		driver.quit();
	}

}
