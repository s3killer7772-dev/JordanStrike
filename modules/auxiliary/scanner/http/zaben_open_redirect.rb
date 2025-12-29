require 'msf/core'

class MetasploitModule < Msf::Auxiliary
  include Msf::Exploit::Remote::HttpClient
  include Msf::Auxiliary::Scanner

  def initialize(info = {})
    super(update_info(info,
      'Name'        => 'JordanStrike OPEN_REDIRECT Scanner',
      'Description' => %q{
        Mohammad Al-Zaben OPEN_REDIRECT Detection Module
      },
      'Author'      => [ 'Mohammad Al-Zaben' ],
      'License'     => MSF_LICENSE,
      'Version'     => '1.0'
    ))

    register_options([
      Opt::RPORT(80),
      OptString.new('TARGETURI', [true, 'The base path', '/'])
    ])
  end

  def run_host(ip)
    vprint_status("Scanning #{ip}:#{rport}")
    
    res = send_request_cgi({
      'method' => 'GET',
      'uri'    => normalize_uri(target_uri.path)
    })

    if res
      print_good("OPEN_REDIRECT scan completed on #{ip}")
    else
      vprint_status("No response from #{ip}")
    end
  end
end
