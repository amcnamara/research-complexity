import Pasts
import Menus

/-! The graph facts needed for the late-target argument. A proposed exit
may be unreachable with the given table and address. Exactness of tail
on changed past bits is assumed only at an actual exit of an actual visit. -/
namespace Revisit
open Finset
open scoped Classical
noncomputable section

structure Records (I V : Type) where
  past : V → Finset I
  visit : V → Table I → I → Prop
  leave : V → Table I → V
  tail : V → Table I → I → Bool
  prefix_ok : ∀ u x y, (∀ i ∈ past u, x i = y i) → ∀ i, visit u x i ↔ visit u y i
  suffix_ok : ∀ u x i, visit u x i → ∀ y, (∀ j, j ∉ past (leave u x) → x j = y j) →
    tail (leave u x) y i = x i

namespace Records
variable {I V : Type} [Fintype I] [DecidableEq I] (R : Records I V)

omit [Fintype I] in
def erase (w : V) (x : Table I) : Table I := fun i => if i ∈ R.past w then false else x i

omit [Fintype I] in
def trial (u w : V) : Trial I where
  ask x := (R.past w \ R.past u).filter (R.visit u x)
  say x := R.tail w (R.erase w x)
  stable x y h := by
    have same := R.prefix_ok u x y (fun j hj => h j fun mem =>
      (mem_sdiff.mp (mem_filter.mp mem).1).2 hj)
    have eq : R.erase w x = R.erase w y := by
      funext j
      by_cases jw : j ∈ R.past w
      · simp [erase,jw]
      have e := h j (fun mem => jw (mem_sdiff.mp (mem_filter.mp mem).1).1)
      simp [erase,jw,e]
    refine ⟨?_,by rw [eq]⟩
    exact filter_congr fun j _ => same j

def served (u : V) (x : Table I) := (R.trial u (R.leave u x)).ask x

omit [Fintype I] in
theorem actual (u : V) (x : Table I) : (R.trial u (R.leave u x)).correct x := by
  intro i hi
  have vis : R.visit u x i := (mem_filter.mp hi).2
  exact R.suffix_ok u x i vis (R.erase (R.leave u x) x) fun j hj => by simp [erase,hj]

variable [Fintype V]

theorem hard (k : ℕ) (few : (Fintype.card V)^2 < 2^k) :
    ∃ x : Table I, ∀ u, (R.served u x).card < k := by
  have size : Fintype.card (V × V) < 2^k := by rw [Fintype.card_prod, ← sq]; exact few
  obtain ⟨x,h⟩ := Trial.hard (fun p : V × V => R.trial p.1 p.2) k size
  exact ⟨x,fun u => h (u,R.leave u x) (R.actual u x)⟩

/-- The prefix in a certificate needs no preassigned repeat identity. -/
structure GateEvidence (W G : Type) [DecidableEq W] where
  gate : V → G
  distinct : Function.Injective (fun u => (gate u, R.past u))
  tree : G → Tree W (Finset I)
  path : ∀ u, ∃ old x, (tree (gate u)).forces old x 1 (R.past u)ᶜ

theorem capacity {W G : Type} [DecidableEq W] [Fintype G] (a : R.GateEvidence W G) :
    Fintype.card V ≤ 2 * Fintype.card G := by
  let fiber (g : G) := univ.filter fun v => a.gate v = g
  have each (g : G) : (fiber g).card ≤ 2 := by
    have bound := (a.tree g).pasts ((fiber g).image R.past) 1 (by
      intro A hA
      obtain ⟨u,hu,rfl⟩ := mem_image.mp hA
      rw [← (mem_filter.mp hu).2]
      exact a.path u)
    have uniq : Set.InjOn R.past ↑(fiber g) := by
      intro u hu v hv e
      exact a.distinct (Prod.ext ((mem_filter.mp hu).2.trans (mem_filter.mp hv).2.symm) e)
    rw [card_image_of_injOn uniq] at bound
    exact bound
  have cover : (univ : Finset V) ⊆ univ.biUnion fiber :=
    fun v hv => mem_biUnion.mpr ⟨a.gate v,mem_univ _,mem_filter.mpr ⟨hv,rfl⟩⟩
  have b := ((card_le_card cover).trans card_biUnion_le).trans
    (sum_le_card_nsmul univ _ 2 (fun g _ => each g))
  simpa only [card_univ,nsmul_eq_mul,Nat.cast_id,mul_comm] using b

#print axioms capacity
#print axioms hard
end Records
end
end Revisit
