import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Log

namespace ResidualRanks

/-- Decode two monotone counters from a single exact flag and lower cuts. -/
theorem decode {b r t r' t' : ℕ} (bpos : 0 < b) (hr : r' ≤ r) (ht : t' ≤ t)
    (he : b * r' + t' = b * r + t) : r' = r ∧ t' = t := by
  have eqr : r' = r := by
    by_contra h
    have := Nat.mul_lt_mul_of_pos_left (show r' < r by omega) bpos
    omega
  subst r'
  omega

/-- The omitted-group cut forces the local rank to be exact. -/
theorem localRank {i t others total : ℕ}
    (lower : i ≤ t) (cut : total - i ≤ others) (flag : total = others + t) :
    i = t := by omega

/-- In an unpinned positive the large rank is constant. No member of
this residue class strictly below the negative maximum beats the pin. -/
theorem nextLabel {b t localRank next : ℕ} (space : 2 ≤ b) (rank : 2 ≤ t)
    (win : b * localRank + t < b * next + t) :
    b * localRank + t ≤ b * next + (t - 2) := by
  have h : localRank + 1 ≤ next := by
    by_contra h'
    have := Nat.mul_le_mul_left b (show next ≤ localRank by omega)
    omega
  have hh := Nat.mul_le_mul_left b h
  rw [Nat.mul_add, Nat.mul_one] at hh
  omega

/-- If the total scores coincide, every marked summand is tight. -/
theorem tight {ι : Type} (s : Finset ι) (q a : ι → ℕ)
    (small : ∀ i ∈ s, q i ≤ a i) (eq : ∑ i ∈ s, q i = ∑ i ∈ s, a i) :
    ∀ i ∈ s, q i = a i := by
  intro i hi
  by_contra hne
  have h := Finset.sum_lt_sum small ⟨i, hi, lt_of_le_of_ne (small i hi) hne⟩
  exact (ne_of_lt h) eq

open Finset
open scoped Classical

/-- One nonempty minority cell on a coordinate separating two vectors. -/
theorem split {ι : Type} (S : Finset (ι → Bool)) (x y : ι → Bool)
    (hx : x ∈ S) (hy : y ∈ S) (hne : x ≠ y) :
    ∃ (i : ι) (b : Bool), (S.filter (fun u => u i = b)).Nonempty ∧
      2 * (S.filter (fun u => u i = b)).card ≤ S.card := by
  have : ∃ i, x i ≠ y i := by
    by_contra h
    exact hne (funext fun i => by by_contra h'; exact h ⟨i,h'⟩)
  obtain ⟨i,hi⟩ := this
  have total := filter_card_add_filter_neg_card_eq_card (s := S) (fun u => u i = x i)
  have swap : (S.filter fun u => ¬u i = x i) = S.filter (fun u => u i = y i) := by
    ext u
    simp only [mem_filter]
    have extb : ∀ a b c : Bool, b ≠ c → (a ≠ b ↔ a = c) := by decide
    exact and_congr_right fun _ => extb _ _ _ hi
  rw [swap] at total
  by_cases h : 2 * (S.filter (fun u => u i = x i)).card ≤ S.card
  · exact ⟨i,x i,⟨x,mem_filter.mpr ⟨hx,rfl⟩⟩,h⟩
  · exact ⟨i,y i,⟨y,mem_filter.mpr ⟨hy,rfl⟩⟩,by omega⟩

/-- A single projection pattern isolates one member of a family.
Using a strict power upper bound avoids rounding in the induction. -/
theorem isolate {ι : Type} (n : ℕ) (S : Finset (ι → Bool))
    (live : S.Nonempty) (bound : S.card < 2^(n+1)) :
    ∃ t : Finset ι, t.card ≤ n ∧ ∃ x ∈ S,
      ∀ y ∈ S, (∀ i ∈ t, y i = x i) → y = x := by
  induction n generalizing S with
  | zero =>
    obtain ⟨x,hx⟩ := live
    refine ⟨∅,by simp,x,hx,?_⟩
    intro y hy _
    have size : S.card ≤ 1 := by exact Nat.le_of_lt_succ (show S.card < 2 by simpa using bound)
    exact card_le_one.mp size y hy x hx
  | succ n ih =>
    obtain ⟨x,hx⟩ := live
    by_cases h : ∀ y ∈ S, y = x
    · exact ⟨∅,by simp,x,hx,fun y hy _ => h y hy⟩
    replace h : ∃ y ∈ S, y ≠ x := by
      exact not_forall.mp h |>.imp fun _ => Classical.not_imp.mp
    obtain ⟨y,hy,ne⟩ := h
    obtain ⟨i,b,live',small⟩ := split S y x hy hx ne
    rw [pow_succ _ (n+1)] at bound
    obtain ⟨t,size,u,hu,unique⟩ := ih _ live' (by omega)
    obtain ⟨huS,bit⟩ := mem_filter.mp hu
    refine ⟨insert i t, le_trans (card_insert_le _ _) (Nat.succ_le_succ size),u,huS,?_⟩
    intro v hv equal
    exact unique v (mem_filter.mpr ⟨hv, (equal i (mem_insert_self _ _)).trans bit⟩)
      (fun j hj => equal j (mem_insert_of_mem hj))

theorem dictionary {ι : Type} (S : Finset (ι → Bool)) (live : S.Nonempty) :
    ∃ t : Finset ι, t.card ≤ Nat.log 2 S.card ∧ ∃ x ∈ S,
      ∀ y ∈ S, (∀ i ∈ t, y i = x i) → y = x :=
  isolate _ S live (Nat.lt_pow_succ_log_self (by decide) _)

#print axioms decode
#print axioms localRank
#print axioms nextLabel
#print axioms tight
#print axioms dictionary
end ResidualRanks
