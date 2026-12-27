import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Local completion and agreement lemmas for (10), and the rail
addition used on branch trees in (11) and parallel classes in (12). -/
namespace PartialStars
open Finset
abbrev Bit := ZMod 2
abbrev Letter := Option Bit

def allows (l : Letter) (t : Bit) : Prop := l = none ∨ l = some t

def reads (a b : Letter) (t : Bit) : Prop :=
  allows a t ∧ allows b t ∧ ¬ (a = none ∧ b = none)

theorem sameBit {a b : Letter} {u v : Bit} (p : reads a b u) (q : reads a b v) :
    u = v := by
  by_cases h : a = none
  · have n : b ≠ none := fun hb => p.2.2 ⟨h,hb⟩
    exact Option.some.inj (((p.2.1.resolve_left n).symm).trans (q.2.1.resolve_left n))
  · exact Option.some.inj (((p.1.resolve_left h).symm).trans (q.1.resolve_left h))

variable {I : Type} [DecidableEq I]
def holes (s : Finset I) (a : I → Letter) := s.filter (fun i => a i = none)
def completes (s : Finset I) (c : Bit) (a : I → Letter) (t : I → Bit) :=
  (∑ i ∈ s, t i) = c ∧ ∀ i ∈ s, allows (a i) (t i)

omit [DecidableEq I] in
theorem validAtStar {s : Finset I} {a b : I → Letter} {t : I → Bit} {c : Bit}
    (pass : ∀ i ∈ s, reads (a i) (b i) (t i)) (eq : ∑ i ∈ s, t i = c) :
    completes s c a t ∧ completes s c b t :=
  ⟨⟨eq,fun i hi => (pass i hi).1⟩, ⟨eq,fun i hi => (pass i hi).2.1⟩⟩

theorem forced {s : Finset I} {a : I → Letter} {u t : I → Bit} {c : Bit}
    (small : (holes s a).card ≤ 1)
    (p : completes s c a u) (q : completes s c a t) {i : I} (hi : i ∈ s) : u i = t i := by
  have eq : ∀ j ∈ s, a j ≠ none → u j = t j := by
    intro j hj n
    exact Option.some.inj (((p.2 j hj).resolve_left n).symm.trans ((q.2 j hj).resolve_left n))
  by_cases h : a i = none
  · have other : ∑ j ∈ s.erase i, u j = ∑ j ∈ s.erase i, t j := by
      refine sum_congr rfl ?_
      intro j hj
      obtain ⟨ne,mem⟩ := mem_erase.mp hj
      apply eq j mem
      intro m
      exact ne (card_le_one.mp small j (mem_filter.mpr ⟨mem,m⟩) i (mem_filter.mpr ⟨hi,h⟩))
    have allEq := p.1.trans q.1.symm
    rw [← add_sum_erase _ _ hi, ← add_sum_erase _ t hi, other] at allEq
    exact add_right_cancel allEq
  · exact eq i hi h

theorem subcubic {s : Finset I} {a b : I → Letter} {t : I → Bit}
    (degree : s.card ≤ 3) (pass : ∀ i ∈ s, reads (a i) (b i) (t i)) :
    (holes s a).card ≤ 1 ∨ (holes s b).card ≤ 1 := by
  have d : Disjoint (holes s a) (holes s b) := by
    rw [disjoint_left]
    intro i hi h
    obtain ⟨mem,ha⟩ := mem_filter.mp hi
    exact (pass i mem).2.2 ⟨ha,(mem_filter.mp h).2⟩
  have l : holes s a ∪ holes s b ⊆ s :=
    union_subset (filter_subset _ _) (filter_subset _ _)
  have k := card_le_card l
  rw [card_union_of_disjoint d] at k
  omega

/-- The originating tuple at one endpoint forces the rail. The Bob
completion at the other endpoint must have the same bit if the
displayed letters match and both tuples pass with correct parity. -/
theorem across {s s' : Finset I} {i : I} (hi : i ∈ s) (hj : i ∈ s')
    {a a' b : I → Letter} {z z' u v : I → Bit} {c c' : Bit}
    (match_i : a i = a' i)
    (p : ∀ e ∈ s, reads (a e) (b e) (z e)) (ep : ∑ e ∈ s, z e = c)
    (q : ∀ e ∈ s', reads (a' e) (b e) (z' e)) (eq : ∑ e ∈ s', z' e = c')
    (hu : (holes s a).card ≤ 1) (hv : (holes s' b).card ≤ 1)
    (fu : completes s c a u) (fv : completes s' c' b v) : u i = v i := by
  have left := forced hu fu (validAtStar p ep).1 hi
  have right := forced hv fv (validAtStar q eq).2 hj
  have pi := p i hi
  rw [match_i] at pi
  exact left.trans ((sameBit pi (q i hj)).trans right.symm)

def railSum (A B : Bit → Prop) (z : Bit) := ∃ a b, A a ∧ B b ∧ z = a + b

theorem witnesses {A B : Bit → Prop} {a b : Bit} (ha : A a) (hb : B b) :
    railSum A B (a+b) := ⟨a,b,ha,hb,rfl⟩

theorem restricted {A B : Bit → Prop} {a b : Bit}
    (ha : ∀ u, A u → u = a) (hb : ∀ u, B u → u = b) (z : Bit)
    (hz : railSum A B z) : z = a+b := by
  obtain ⟨u,v,hu,hv,rfl⟩ := hz
  rw [ha u hu, hb v hv]

/-- Replace a forced star by its completion. At a passing central
star the same common bits work after both private visits. -/
def visit (s : Finset I) (a : I → Letter) (u : I → Bit) (i : I) : Letter :=
  if (holes s a).card ≤ 1 then some (u i) else a i

theorem visitReads {s : Finset I} {c : Bit} {a b : I → Letter} {z u v : I → Bit}
    (p : ∀ e ∈ s, reads (a e) (b e) (z e)) (e : ∑ j ∈ s, z j = c)
    (f : completes s c a u) (g : completes s c b v) {i : I} (hi : i ∈ s) :
    reads (visit s a u i) (visit s b v i) (z i) := by
  have cpl := validAtStar p e
  have ha : allows (visit s a u i) (z i) := by
    unfold visit
    split
    · rename_i h
      exact Or.inr (congrArg some (forced h f cpl.1 hi))
    · exact (p i hi).1
  have hb : allows (visit s b v i) (z i) := by
    unfold visit
    split
    · rename_i h
      exact Or.inr (congrArg some (forced h g cpl.2 hi))
    · exact (p i hi).2.1
  refine ⟨ha, hb, ?_⟩
  rintro ⟨h₁,h₂⟩
  apply (p i hi).2.2
  unfold visit at h₁ h₂
  split at h₁
  · contradiction
  split at h₂
  · contradiction
  exact ⟨h₁,h₂⟩

def stable (s : Finset I) (c : Bit) (a : I → Letter) : Prop :=
  (holes s a).card ≤ 1 → ∃ u : I → Bit, (∀ i ∈ s, a i = some (u i)) ∧
    ∑ i ∈ s, u i = c

/-- No vertex answer on the product of the two stable domains. -/
theorem noVertex {s : Finset I} {c : Bit} {a b : I → Letter} {z : I → Bit}
    (deg : s.card ≤ 3) (p : ∀ i ∈ s, reads (a i) (b i) (z i))
    (sa : stable s c a) (sb : stable s c b) : ∑ i ∈ s, z i = c := by
  have exactSum : ∀ a : I → Letter, stable s c a → (holes s a).card ≤ 1 →
      (∀ i ∈ s, allows (a i) (z i)) → ∑ i ∈ s, z i = c := by
    intro x sx hx ok
    obtain ⟨u, hu, he⟩ := sx hx
    refine Eq.trans (sum_congr rfl ?_) he
    intro i hi
    have bit := ok i hi
    rw [hu i hi] at bit
    simpa [allows, eq_comm] using bit
  rcases subcubic deg p with left | right
  · exact exactSum _ sa left (fun i hi => (p i hi).1)
  · exact exactSum _ sb right (fun i hi => (p i hi).2.1)

#print axioms visitReads
#print axioms noVertex
#print axioms sameBit
#print axioms validAtStar
#print axioms forced
#print axioms subcubic
#print axioms across
#print axioms witnesses
#print axioms restricted
end PartialStars
