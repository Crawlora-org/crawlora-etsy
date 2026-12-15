use crawlora_etsy::{Client, EtsySearchParams, ModelEtsySearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .etsy
        .search(EtsySearchParams {
            q: Some("ceramic mug".to_owned()),
            limit: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelEtsySearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
