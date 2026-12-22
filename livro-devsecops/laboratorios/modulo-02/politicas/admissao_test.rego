package livro.admissao_test

import data.livro.admissao

valido := {
	"kind": "Deployment",
	"spec": {"template": {"spec": {
		"automountServiceAccountToken": false,
		"containers": [{
			"name": "http",
			"image": "registry.example/app@sha256:0000000000000000000000000000000000000000000000000000000000000001",
			"securityContext": {"runAsNonRoot": true, "allowPrivilegeEscalation": false},
		}],
	}}},
}

com_container(patch) := object.union(valido, {"spec": {"template": {"spec": {
	"automountServiceAccountToken": false,
	"containers": [object.union(valido.spec.template.spec.containers[0], patch)],
}}}})

test_deployment_valido_e_permitido if {
	admissao.allow with input as valido
}

test_token_montado_e_negado if {
	entrada := json.patch(valido, [{"op": "replace", "path": "/spec/template/spec/automountServiceAccountToken", "value": true}])
	not admissao.allow with input as entrada
	admissao.deny["token de ServiceAccount montado automaticamente"] with input as entrada
}

test_tag_mutavel_e_negada if {
	entrada := com_container({"image": "registry.example/app:latest"})
	not admissao.allow with input as entrada
	admissao.deny["http: imagem sem digest"] with input as entrada
}

test_sem_security_context_e_negado if {
	entrada := json.remove(valido, ["/spec/template/spec/containers/0/securityContext"])
	not admissao.allow with input as entrada
	admissao.deny["http: sem securityContext"] with input as entrada
}

test_root_e_negado if {
	entrada := com_container({"securityContext": {"runAsNonRoot": false, "allowPrivilegeEscalation": false}})
	not admissao.allow with input as entrada
	admissao.deny["http: pode executar como root"] with input as entrada
}

test_escalada_e_negada if {
	entrada := json.remove(valido, ["/spec/template/spec/containers/0/securityContext/allowPrivilegeEscalation"])
	not admissao.allow with input as entrada
	admissao.deny["http: escalada de privilegio permitida"] with input as entrada
}

test_entrada_vazia_e_negada if {
	not admissao.allow with input as {}
}

test_lista_vazia_de_conteineres_e_negada if {
	entrada := json.patch(valido, [{"op": "replace", "path": "/spec/template/spec/containers", "value": []}])
	not admissao.allow with input as entrada
	admissao.deny["Deployment sem conteineres"] with input as entrada
}
