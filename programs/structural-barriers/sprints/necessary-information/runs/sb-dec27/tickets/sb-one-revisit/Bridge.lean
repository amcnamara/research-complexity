import Size
import Wires

/-! Form the record certificate from actual paths in an unfolded diagram.
The only equality inputs used for the answer are at the indicated diagonal
assignments. Off the diagonal we require the coverage and query bounds. -/
namespace Revisit
open Tree Finset
noncomputable section

abbrev Assignment (A I : Type) := A ⊕ I → Bool

def diag {A I : Type} (address : I → A → Bool) (i : I) (x : Table I) :
    Assignment A I := Sum.elim (address i) x

def occurs {A I : Type} [DecidableEq I] (t u : Tree (A ⊕ I) Bool)
    (R : Finset I) (y : Assignment A I) :=
  ∃ p, Reaches y t p u ∧ ∀ i, i ∈ R ↔ Sum.inr i ∈ p

structure Diagram (A I V G : Type) [Fintype A] [DecidableEq A] [Fintype I] [DecidableEq I] where
  top : Tree (A ⊕ I) Bool
  suffix : G → Tree (A ⊕ I) Bool
  address : I → A → Bool
  gate : V → G
  past : V → Finset I
  distinct : Function.Injective fun u => (gate u,past u)
  legal : Legal top (Sum.inr : I → A ⊕ I)
  correct : ∀ i x, top.result (diag address i x) = x i
  real : ∀ u, ∃ y, occurs top (suffix (gate u)) (past u) y
  leave : V → Table I → V
  exit_visit : ∀ u x i, occurs top (suffix (gate u)) (past u) (diag address i x) →
    occurs top (suffix (gate (leave u x))) (past (leave u x)) (diag address i x)

namespace Diagram
variable {A I V G : Type} [Fintype A] [DecidableEq A] [Fintype I] [DecidableEq I]
    (D : Diagram A I V G)

def visit (u : V) (x : Table I) (i : I) :=
  occurs D.top (D.suffix (D.gate u)) (D.past u) (diag D.address i x)

lemma preserve (u : V) (x y : Table I) (same : ∀ j ∈ D.past u, x j = y j)
    (i : I) (h : D.visit u x i) : D.visit u y i := by
  obtain ⟨p,hit,mem⟩ := h
  refine ⟨p,hit.change ?_,mem⟩
  intro w hw
  cases w with
  | inl => rfl
  | inr j => exact same j ((mem j).mpr hw)

theorem replay (u : V) (x : Table I) (i : I) (h : D.visit u x i)
    (y : Table I) (same : ∀ j, j ∉ D.past u → x j = y j) :
    (D.suffix (D.gate u)).result (diag D.address i y) = x i := by
  obtain ⟨p,hit,mem⟩ := h
  refine Eq.trans (b := (D.suffix (D.gate u)).result (diag D.address i x))
    (on_path _ ?_).symm (hit.tail.trans (D.correct i x))
  intro w hw
  cases w with
  | inl => rfl
  | inr j =>
    have absent := (remaining D.legal hit j).mp hw
    exact same j fun hj => absent ((mem j).mp hj)

def records : Records I V where
  past := D.past
  visit := D.visit
  leave := D.leave
  tail u y i := (D.suffix (D.gate u)).result (diag D.address i y)
  prefix_ok u x y same i :=
    ⟨D.preserve u x y same i,D.preserve u y x (fun j hj => (same j hj).symm) i⟩
  suffix_ok u x i h := D.replay _ x i (D.exit_visit u x i h)

def evidence : D.records.GateEvidence (A ⊕ I) G where
  gate := D.gate
  distinct := D.distinct
  tree g := stamp Sum.inr (D.suffix g) ∅
  path u := by
    obtain ⟨y,p,hit,mem⟩ := D.real u
    exact ⟨p.toFinset,y,certified D.legal hit mem⟩

theorem lower [Fintype V] [Fintype G] (n : ℕ) (num : Fintype.card I = 2^n)
    (path : 2^n+1 ≤ Fintype.card G) (rows : ∀ x, Nonempty (Paths D.records x n)) :
    n * 2^n ≤ 1352 * Fintype.card G :=
  size n num path D.records D.evidence rows

#print axioms preserve
#print axioms replay
#print axioms evidence
#print axioms lower
end Diagram
end
end Revisit
