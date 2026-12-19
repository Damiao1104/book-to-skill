# Politica didatica de admissao para Deployments (capitulo 2.9).
# Contrato: a entrada e um objeto Deployment; a politica devolve
# "allow" (booleano) e "deny" (conjunto de mensagens).
# Fora do escopo: initContainers, contenedores efemeros, outros workloads.
package livro.admissao

default allow := false

containers := object.get(input, ["spec", "template", "spec", "containers"], [])

pod_spec := object.get(input, ["spec", "template", "spec"], {})

deny contains "entrada nao e um Deployment" if {
	input.kind != "Deployment"
}

deny contains "entrada nao e um Deployment" if {
	not input.kind
}

deny contains "Deployment sem conteineres" if {
	count(containers) == 0
}

deny contains "token de ServiceAccount montado automaticamente" if {
	object.get(pod_spec, "automountServiceAccountToken", true) != false
}

deny contains sprintf("%s: imagem sem digest", [c.name]) if {
	some c in containers
	not contains(object.get(c, "image", ""), "@sha256:")
}

deny contains sprintf("%s: sem securityContext", [c.name]) if {
	some c in containers
	not c.securityContext
}

deny contains sprintf("%s: pode executar como root", [c.name]) if {
	some c in containers
	c.securityContext
	not nao_root(c)
}

deny contains sprintf("%s: escalada de privilegio permitida", [c.name]) if {
	some c in containers
	c.securityContext
	object.get(c.securityContext, "allowPrivilegeEscalation", true) != false
}

nao_root(c) if c.securityContext.runAsNonRoot == true

nao_root(c) if {
	not c.securityContext.runAsNonRoot == false
	object.get(pod_spec, ["securityContext", "runAsNonRoot"], false) == true
}

allow if {
	input.kind == "Deployment"
	count(deny) == 0
}
