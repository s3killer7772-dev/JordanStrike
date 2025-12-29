class MetasploitModule < Msf::Auxiliary
  include Msf::Exploit::Remote::HttpClient

  def initialize(info = {})
    super(update_info(info,
      'Name'        => 'JordanStrike XSS Scanner',
      'Description' => 'Mohammad Al-Zaben XSS Detection Module',
      'Author'      => [ 'Mohammad Al-Zaben' ],
      'License'     => MSF_LICENSE
    ))
    register_options([Opt::RPORT(80)])
  end

  def run_host(ip)
    print_status("Scanning #{ip}")
  end
end
