import Moments
import Agreement

/-! The only budget property used is stability on the actual transcript.
The decoder returns an arbitrary tag and uses a separate row log. -/

namespace Decoding
open Residual Pointers Agreement Finset
open scoped Classical
noncomputable section
variable {V : Type} {t q r : ℕ}

abbrev Answer (V : Type) (t : ℕ) := V → Input t → Tag t

def Decoder (tag : V → Tag t) (r : ℕ) (a : Answer V t) (K : Log V t) : Prop :=
  ∀ v x, (K v x).card ≤ r ∧ ∀ y, readAt x (tag v) = readAt y (tag v) →
    (∀ i ∈ K v x, x.2 i = y.2 i) → K v y = K v x ∧ a v y = a v x

variable (tag : V → Tag t) (s p : Pointer V t) (a : Answer V t) (R T K : Log V t)

def rows (v u : V) (b : Bool) (x : Input t) := seen R T x v u b ∪ K v x

def piece (v : V) (d : Tag t) (j : V × Bool × Finset (Fin t)) (x : Input t) : ℤ :=
  if rows R T K v j.1 j.2.1 x = j.2.2 then
    (if a v x = d then 1 else 0) * incidence s p x v j.1 j.2.1
  else 0

variable {tag s p a R T K}
variable (hs : Budget tag q s R) (hp : Budget tag q p T) (ha : Decoder tag r a K)
include hs hp ha

theorem row_count (v u : V) (b : Bool) (x : Input t) :
    (rows R T K v u b x).card ≤ 2*q+r := by
  apply (card_union_le _ _).trans
  refine Nat.add_le_add ?_ (ha v x).1
  rw [two_mul]
  cases b
  · exact (card_union_le _ _).trans (Nat.add_le_add (hs v x).1 (hp u x).1)
  · exact (card_union_le _ _).trans (Nat.add_le_add (hs u x).1 (hp v x).1)

theorem observe (v u : V) (b : Bool) (x y : Input t)
    (hv : readAt x (tag v) = readAt y (tag v))
    (hu : readAt x (tag u) = readAt y (tag u))
    (hr : ∀ i ∈ rows R T K v u b x, x.2 i = y.2 i) :
    rows R T K v u b y = rows R T K v u b x ∧ a v y = a v x ∧
      incidence s p y v u b = incidence s p x v u b := by
  obtain ⟨h,e⟩ := stable s p R T tag hs hp v u b x y hv hu
    (fun i hi => hr i (mem_union_left _ hi))
  obtain ⟨hk,ea⟩ := (ha v x).2 y hv (fun i hi => hr i (mem_union_right _ hi))
  exact ⟨by rw [rows,rows,h,hk],ea,e⟩

theorem observes_piece (v u : V) (d : Tag t) (b : Bool) (S : Finset (Fin t)) :
    Reads (tag v) (tag u) S (piece s p a R T K v d (u,b,S)) := by
  intro x y hv hu hr
  by_cases hx : rows R T K v u b x = S
  · obtain ⟨h,e,g⟩ := observe hs hp ha v u b x y hv hu (hx.symm ▸ hr)
    simp [piece,h,e,g,hx]
  · have hy : rows R T K v u b y ≠ S := by
      intro h
      have he := observe hs hp ha v u b y x hv.symm hu.symm
        (fun i hi => (hr i (h ▸ hi)).symm)
      exact hx (he.1.trans h)
    simp [piece,hx,hy]

variable [Fintype V]

def part (s p : Pointer V t) (a : Answer V t) (v : V) (d : Tag t) (x : Input t) : ℤ :=
  (if a v x = d then 1 else 0) * flow s p x v

theorem decomposition (v : V) (d : Tag t) {A C : Finset (Fin t)} {n : ℕ}
    (bound : ∀ u b x, (rows R T K v u b x).card ≤ n)
    (bigA : n+2 < A.card) (bigC : n+2 < C.card) :
    Pieces A C (tag v) (fun j => tag j.1) (piece s p a R T K v d) (part s p a v d) := by
  constructor
  · rintro ⟨u,b,S⟩
    by_cases h : S.card ≤ n
    · exact ⟨S, by omega, by omega, observes_piece hs hp ha v u d b S⟩
    refine ⟨∅,by simp; omega,by simp; omega,?_⟩
    intro x y _ _ _
    have he (x : Input t) : rows R T K v u b x ≠ S :=
      fun e => h (e ▸ bound u b x)
    simp [piece,he]
  · intro x
    simp only [Fintype.sum_prod_type,part,flow,mul_sum]
    simp [piece]

omit hs hp ha in
theorem balance_answers (s p : Pointer V t) (a : Answer V t) (root : V)
    (x : Input t) (hroot : flow s p x root = -1) :
    ∑ v ∈ univ.erase root, ∑ d, part s p a v d x = 1 := by
  have hz : ∑ v, flow s p x v = 0 := by
    simp only [flow, Fintype.sum_bool, incidence, if_true, Bool.false_eq_true, if_false,
      ← sub_eq_add_neg, sum_sub_distrib]
    rw [sum_comm, sub_self]
  have he := add_sum_erase (univ : Finset V) (flow s p x) (mem_univ root)
  rw [hz,hroot] at he
  simp only [part,← sum_mul]
  simp
  omega

variable (root : V) (source : ∀ x, flow s p x root = -1)
    (correct : ∀ x v, v ≠ root → flow s p x v ≠ 0 → Valid x (a v x))
include source correct

/-- This finer bound counts the union of the three logs, allowing overlap. -/
theorem union_bound {n : ℕ}
    (bound : ∀ v, v ≠ root → ∀ u b x, (rows R T K v u b x).card ≤ n) :
    t ≤ 2*n+5 := by
  by_contra h
  have hcard : n+3 ≤ (univ : Finset (Fin t)).card := by simp; omega
  obtain ⟨A, _, hA⟩ := exists_subset_card_eq hcard
  have hC : n+3 ≤ Aᶜ.card := by rw [card_compl, Fintype.card_fin]; omega
  have hd : Disjoint A Aᶜ := disjoint_left.mpr fun _ h1 h2 => (mem_compl.mp h2) h1
  have hz : ∑ x, ∑ v ∈ univ.erase root, ∑ d,
      D A Aᶜ univ x * part s p a v d x = 0 := by
    rw [sum_comm]
    apply sum_eq_zero
    intro v hv
    have nv := (mem_erase.mp hv).1
    rw [sum_comm]
    apply sum_eq_zero
    intro d _
    apply transfer (d := d) hd (decomposition hs hp ha v d (bound v nv) (by omega) (by omega))
    intro x hx
    by_cases e : a v x = d
    · rw [← e]
      apply correct x v nv
      intro he
      simp [part,he] at hx
    simp [part,e] at hx
  have bal (x : Input t) := balance_answers s p a root x (source x)
  simp_rw [← mul_sum, bal, mul_one] at hz
  rw [total hd (card_pos.mp (by omega)) (card_pos.mp (by omega))] at hz
  have hn : (Fintype.card (Input t) : ℤ) ≠ 0 := Nat.cast_ne_zero.mpr Fintype.card_pos.ne'
  omega

/-- Every nonroot imbalance decodes, even with arbitrary input-dependent answers. -/
theorem lower_bound : t ≤ 4*q+2*r+5 := by
  have h := union_bound hs hp ha root source correct (n := 2*q+r)
    (fun v _ => row_count hs hp ha v)
  omega

#print axioms Decoding.union_bound
#print axioms Decoding.lower_bound
end
end Decoding
