import Charge

/-! Table ranks and exits. A record distinguishes histories, while the
uninterrupted suffix and its first cell are properties of a gate. -/
namespace Revisit.Gap
open Finset
open scoped Classical
noncomputable section

variable {I V G : Type} [Fintype I] [DecidableEq I]
  {R : Records I V} {x : Table I} {n k : ℕ} {P : Paths R x n k}

structure Scan (P : Paths R x n k) (G : Type) where
  gate : V → G
  len : G → ℕ
  head : G → Finset I
  tail : G → Finset I
  one : ∀ g, (head g).card ≤ 1
  time : ∀ u, P.run u = len (gate u)
  limit : ∀ i s, s < 2^n → s + P.run (P.row i s) ≤ 2^n
  step : ∀ i s, s < 2^n →
    R.past (P.row i (s+1)) \ R.past (P.row i s) ⊆ head (gate (P.row i s))
  ends : ∀ i s, s < 2^n →
    R.past (P.row i (s + P.run (P.row i s))) \ R.past (P.row i s) = tail (gate (P.row i s))

variable (P) (S : Scan P G)

def stop (i : I) (s : ℕ) := s + P.run (P.row i s)
def mark (i : I) := insert (2^n) (P.bounds i)

lemma forward (i : I) (s : ℕ) (h : s < 2^n) : s < stop P i s :=
  Nat.lt_add_of_pos_right (P.pos i s h)

include S
lemma boundary (i : I) (s : ℕ) (h : s < 2^n) : stop P i s ∈ mark P i := by
  rcases (S.limit i s h).eq_or_lt with eq|lt
  · exact mem_insert.mpr (Or.inl eq)
  exact mem_insert.mpr (Or.inr (P.address i s lt))

lemma next (i : I) (s a : ℕ) (ha : a ∈ mark P i) (h : s < a) : stop P i s ≤ a := by
  rcases mem_insert.mp ha with rfl|mem
  · exact S.limit i s h
  exact (P.first i a mem s h).2

lemma monotone (i : I) {s t : ℕ} (le : s ≤ t) (lt : t < 2^n) :
    stop P i s ≤ stop P i t :=
  next P S i s _ (boundary P S i t lt) (le.trans_lt (forward P i t lt))

lemma fixed (i : I) {s t : ℕ} (le : s ≤ t) (lt : t < stop P i s) (h : s < 2^n) :
    stop P i t = stop P i s :=
  le_antisymm (next P S i t _ (boundary P S i s h) lt)
    (monotone P S i le (lt.trans_le (S.limit i s h)))

omit S
variable [Fintype V]
def dest (R : Records I V) (x : Table I) (u : V) := R.past (R.leave u x)
def fiber (R : Records I V) (x : Table I) (D : Finset I) :=
  univ.filter fun u => dest R x u = D
def many (R : Records I V) (x : Table I) (U : ℕ) :=
  univ.filter fun D => U ≤ (fiber R x D).card

lemma cost (R : Records I V) (x : Table I) (U : ℕ) :
    (many R x U).card * U ≤ Fintype.card V := by
  have low := sum_le_sum (s := many R x U)
    (fun D h => (show U ≤ (fiber R x D).card from (mem_filter.mp h).2))
  rw [sum_const,nsmul_eq_mul,Nat.cast_id] at low
  refine low.trans ?_
  rw [← card_biUnion]
  · exact card_le_univ _
  intro d _ e _ ne
  exact disjoint_left.mpr fun _ hu hv => ne
    (((mem_filter.mp hu).2).symm.trans (mem_filter.mp hv).2)

include S in
lemma long (i : I) (s U : ℕ) (hs : s < 2^n) (hu : U ≤ P.run (P.row i s)) :
    R.past (P.row i (stop P i s)) ∈ many R x U := by
  have real (j : ℕ) (hj : j < U) : s+j < 2^n :=
    (Nat.add_lt_add_left (hj.trans_le hu) s).trans_le (S.limit i s hs)
  refine mem_filter.mpr ⟨mem_univ _,le_card_of_inj_on_range (fun j => P.row i (s+j)) ?_ ?_⟩
  · intro j hj
    refine mem_filter.mpr ⟨mem_univ _,?_⟩
    rw [dest,P.end_past i _ (real j hj)]
    exact congrArg (fun a => R.past (P.row i a))
      (fixed P S i (Nat.le_add_right _ _) (Nat.add_lt_add_left (hj.trans_le hu) _) hs)
  intro a ha b hb eq
  have h := congrArg (fun u => (R.past u).card) eq
  dsimp only at h
  rw [P.rank,P.rank,min_eq_left (real a ha).le,min_eq_left (real b hb).le] at h
  omega

def catalog (R : Records I V) (x : Table I) (J : Finset I) (U : ℕ) :=
  insert ∅ (insert J ((many R x U).image fun A => A ∩ J))
def diffs (E : Finset (Finset I)) := (E ×ˢ E).image fun p => p.2 \ p.1

lemma countDiff (R : Records I V) (x : Table I) (J : Finset I) (U : ℕ) :
    (diffs (catalog R x J U)).card ≤ ((many R x U).card+2)^2 := by
  apply card_image_le.trans
  rw [card_product,sq]
  have b : (catalog R x J U).card ≤ (many R x U).card+2 :=
    (card_insert_le _ _).trans (Nat.succ_le_succ ((card_insert_le _ _).trans
      (Nat.succ_le_succ card_image_le)))
  exact Nat.mul_le_mul b b

#print axioms long
#print axioms countDiff
end
end Revisit.Gap
