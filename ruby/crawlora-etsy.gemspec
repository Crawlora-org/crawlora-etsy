require_relative "lib/crawlora/etsy/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-etsy"
  spec.version = Crawlora::Etsy::VERSION
  spec.summary = "Etsy API client for Crawlora (7 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Etsy API. Access marketplace listings, shops, product discovery, and reviews. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-etsy", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-etsy/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
