import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Ring

/-! A finite version of the fiber-selection argument in (5) of reject.md.
    All weights and set sizes are natural numbers. The choice of a pair of
    words may depend on both sets. No independence among blocks is assumed. -/

namespace FiberCover
open Finset
variable {I J X Y : Type}

private theorem mass_bound (w : I → ℕ) (R h : ℕ) (S : Finset I)
    (size : S.card ≤ 2^h)
    (test : ∀ U ⊆ S, U.Nonempty → ∃ i ∈ U, U.card * w i ≤ R) :
    (∑ i ∈ S, w i) ≤ (h+1) * R := by
  classical
  induction h generalizing S with
  | zero =>
    by_cases hs : S.Nonempty
    · obtain ⟨i, hi, hi'⟩ := test S Subset.rfl hs
      have single : S = {i} := by
        apply eq_of_subset_of_card_le (singleton_subset_iff.mpr hi) (by simpa using size) |>.symm
      simpa [single] using hi'
    · simp [not_nonempty_iff_eq_empty.mp hs]
  | succ h ih =>
    by_cases short : S.card ≤ 2^h
    · exact (ih S short test).trans (Nat.mul_le_mul_right R (Nat.le_succ _))
    let U := S.filter fun i ↦ R < 2^h * w i
    have ub : U.card ≤ 2^h := by
      by_contra hn
      have hu := Nat.lt_of_not_ge hn
      obtain ⟨i, hi, hi'⟩ := test U (filter_subset _ _) (card_pos.mp
        (lt_of_le_of_lt (Nat.zero_le _) hu))
      exact not_lt_of_ge ((Nat.mul_le_mul_right (w i) hu.le).trans hi') (mem_filter.mp hi).2
    obtain ⟨V, hU, hV, hv⟩ := exists_subsuperset_card_eq (filter_subset _ _) ub
      (Nat.le_of_not_ge short)
    have rest : (∑ i ∈ S \ V, w i) ≤ R := by
      apply Nat.le_of_mul_le_mul_left _ (show 0 < (2:ℕ)^h from Nat.pow_pos (by decide))
      rw [mul_sum]
      calc
        _ ≤ ∑ _i ∈ S \ V, R := by
          refine sum_le_sum fun i hi ↦ le_of_not_gt fun bad ↦ ?_
          exact (mem_sdiff.mp hi).2 (hU (mem_filter.mpr ⟨(mem_sdiff.mp hi).1, bad⟩))
        _ = (S \ V).card * R := by simp
        _ ≤ _ := by
          apply Nat.mul_le_mul_right
          rw [card_sdiff hV, hv]
          rw [pow_succ] at size
          omega
    have main := ih V hv.le (fun W hw ↦ test W (hw.trans hV))
    rw [← sum_sdiff hV, Nat.succ_mul]
    exact (Nat.add_le_add rest main).trans (Nat.add_comm ..).le

/-- Some set of symbols has at least the following mass in *every* fiber.
    This is the dyadic proof of the harmonic step. -/
theorem offer (w : I → ℕ) (h : ℕ) (S : Finset I) (hs : S.Nonempty)
    (size : S.card ≤ 2^h) :
    ∃ U ⊆ S, U.Nonempty ∧ ∀ i ∈ U, (∑ j ∈ S, w j) ≤ (h+1) * U.card * w i := by
  classical
  let a := ∑ j ∈ S, w j
  by_cases zero : a = 0
  · exact ⟨S, Subset.rfl, hs, fun _ _ ↦ zero.le.trans (Nat.zero_le _)⟩
  by_contra bad
  have test (U : Finset I) (sub : U ⊆ S) (ne : U.Nonempty) :
      ∃ i ∈ U, U.card * ((h+1)*w i) ≤ a-1 := by
    by_contra no
    apply bad
    refine ⟨U, sub, ne, fun i hi ↦ ?_⟩
    have hi' : a-1 < U.card * ((h+1)*w i) := lt_of_not_ge (fun h ↦ no ⟨i,hi,h⟩)
    rw [← mul_assoc, mul_comm U.card] at hi'
    change a ≤ _
    omega
  have hm := mass_bound (fun i ↦ (h+1)*w i) (a-1) h S size test
  rw [← mul_sum] at hm
  have impossible : a ≤ a-1 := Nat.le_of_mul_le_mul_left hm (Nat.succ_pos _)
  omega

#print axioms offer

variable [DecidableEq I] [DecidableEq J]

def fiber (A : Finset X) (l : X → I) (i : I) := A.filter fun x ↦ l x = i

theorem branches (h : ℕ) (l : X → I) (A : Finset X) (ha : A.Nonempty)
    (size : (A.image l).card ≤ 2^h) :
    ∃ U ⊆ A.image l, U.Nonempty ∧ ∀ i ∈ U, A.card ≤ (h+1)*U.card*(fiber A l i).card := by
  have maps : A.toSet.MapsTo l (A.image l) := fun _ hx ↦ mem_image_of_mem _ hx
  have step := offer (fun i ↦ (fiber A l i).card) h (A.image l) (ha.image l) size
  rw [card_eq_sum_card_fiberwise maps]
  exact step

theorem alive (l : X → I) (A : Finset X) {i : I} (hi : i ∈ A.image l) :
    (fiber A l i).Nonempty := by
  obtain ⟨x,hx,he⟩ := mem_image.mp hi
  exact ⟨x, mem_filter.mpr ⟨hx,he⟩⟩

structure Block (X Y I J : Type) where
  left : X → I
  right : Y → J
  hit : I → J → Bool
  cap : ℕ

variable (h : ℕ)

def Valid (p : Block X Y I J) : Prop :=
  ∀ (A : Finset X) (B : Finset Y),
    (A.image p.left).card ≤ 2^h ∧ (B.image p.right).card ≤ 2^h ∧
    ∀ U ⊆ A.image p.left, ∀ V ⊆ B.image p.right,
      U.card * V.card ≤ 2^h ∧
      ((∀ i ∈ U, ∀ j ∈ V, p.hit i j = false) → U.card * V.card ≤ p.cap)

def price (p : Block X Y I J) (i : I) (j : J) : ℕ :=
  (h+1)^2 * (if p.hit i j then 2^h else p.cap)

theorem step (p : Block X Y I J) (valid : Valid h p)
    (A : Finset X) (B : Finset Y) (ha : A.Nonempty) (hb : B.Nonempty) :
    ∃ i ∈ A.image p.left, ∃ j ∈ B.image p.right,
    A.card * B.card ≤ price h p i j *
      ((fiber A p.left i).card * (fiber B p.right j).card) := by
  obtain ⟨small, small', cap⟩ := valid A B
  obtain ⟨U, hu, nu, lu⟩ := branches h p.left A ha small
  obtain ⟨V, hv, nv, lv⟩ := branches h p.right B hb small'
  obtain ⟨whole, miss⟩ := cap U hu V hv
  have choose : ∃ i ∈ U, ∃ j ∈ V,
      U.card*V.card ≤ if p.hit i j then 2^h else p.cap := by
    by_cases ok : ∃ i ∈ U, ∃ j ∈ V, p.hit i j = true
    · obtain ⟨i,hi,j,hj,he⟩ := ok
      exact ⟨i,hi,j,hj,by simpa [he] using whole⟩
    · have all (i) (hi : i ∈ U) (j) (hj : j ∈ V) : p.hit i j = false := by
        cases eq : p.hit i j
        · rfl
        · exact (ok ⟨i, hi, j, hj, eq⟩).elim
      obtain ⟨i,hi⟩ := nu
      obtain ⟨j,hj⟩ := nv
      exact ⟨i,hi,j,hj,by simpa [all i hi j hj] using miss all⟩
  obtain ⟨i, hi, j, hj, bnd⟩ := choose
  refine ⟨i, hu hi, j, hv hj, (Nat.mul_le_mul (lu i hi) (lv j hj)).trans ?_⟩
  calc
    _ = (h+1)^2 * (U.card*V.card) *
        ((fiber A p.left i).card * (fiber B p.right j).card) := by ring
    _ ≤ _ := Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ bnd)

/-- If each complete list of symbols identifies its word, the rectangle
    contains a pair paying the product of all local losses. -/
theorem rectangle (ps : List (Block X Y I J))
    (valid : ∀ p ∈ ps, Valid h p)
    (A : Finset X) (B : Finset Y) (ha : A.Nonempty) (hb : B.Nonempty)
    (lx : ∀ x ∈ A, ∀ z ∈ A, (∀ p ∈ ps, p.left x = p.left z) → x = z)
    (ry : ∀ y ∈ B, ∀ z ∈ B, (∀ p ∈ ps, p.right y = p.right z) → y = z) :
    ∃ x ∈ A, ∃ y ∈ B, A.card * B.card ≤
      (ps.map (fun p ↦ price h p (p.left x) (p.right y))).prod := by
  induction ps generalizing A B with
  | nil =>
    obtain ⟨x,hx⟩ := ha
    obtain ⟨y,hy⟩ := hb
    have a : A.card ≤ 1 := card_le_one.mpr
      (fun u hu v hv ↦ lx u hu v hv (by simp))
    have b : B.card ≤ 1 := card_le_one.mpr
      (fun u hu v hv ↦ ry u hu v hv (by simp))
    exact ⟨x,hx,y,hy,by simpa using Nat.mul_le_mul a b⟩
  | cons p ps ih =>
    obtain ⟨i, hi, j, hj, one⟩ := step h p (valid p (by simp)) A B ha hb
    have sub := fun q (hq : q ∈ ps) ↦ valid q (List.mem_cons_of_mem _ hq)
    have extend := ih sub _ _ (alive p.left A hi) (alive p.right B hj)
    have first (x) (hx : x ∈ fiber A p.left i) (z) (hz : z ∈ fiber A p.left i)
        (agree : ∀ q ∈ ps, q.left x = q.left z) : x = z := by
      apply lx x (mem_filter.mp hx).1 z (mem_filter.mp hz).1
      intro q hq
      rcases List.mem_cons.mp hq with rfl | ht
      · exact (mem_filter.mp hx).2.trans (mem_filter.mp hz).2.symm
      · exact agree q ht
    have second (y) (hy : y ∈ fiber B p.right j) (z) (hz : z ∈ fiber B p.right j)
        (agree : ∀ q ∈ ps, q.right y = q.right z) : y = z := by
      apply ry y (mem_filter.mp hy).1 z (mem_filter.mp hz).1
      intro q hq
      rcases List.mem_cons.mp hq with rfl | ht
      · exact (mem_filter.mp hy).2.trans (mem_filter.mp hz).2.symm
      · exact agree q ht
    obtain ⟨x,hx,y,hy,rest⟩ := extend first second
    refine ⟨x, (mem_filter.mp hx).1, y, (mem_filter.mp hy).1, ?_⟩
    rw [List.map_cons, List.prod_cons, (mem_filter.mp hx).2, (mem_filter.mp hy).2]
    exact one.trans (Nat.mul_le_mul_left _ rest)

#print axioms step
#print axioms rectangle
end FiberCover
