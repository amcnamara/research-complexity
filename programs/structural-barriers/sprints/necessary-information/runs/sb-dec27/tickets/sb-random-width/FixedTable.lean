import Report
import ReadOnce

/-!
Use only the transition model of the exact parent and the prefix replay
lemma. The individual machines have no correctness premise. Full length
and freshness suffice to bound the number of tests, including when
the hypothetical test answers specify two different addresses.
-/

namespace FullRead
open Finset

variable {n : ℕ} {S : Type}

def used (p : Finset (Wire n)) : ℕ := (p.filter (fun w => w.isLeft = true)).card

theorem used_le (p : Finset (Wire n)) : used p ≤ 2*n := by
  have sub : p.filter (fun w => w.isLeft = true) ⊆
      (univ : Finset (Bool × Fin n)).image (Sum.inl : Bool × Fin n → Wire n) := by
    rintro (j | i) h
    · exact mem_image.mpr ⟨j,mem_univ _,rfl⟩
    · simp at h
  simpa [used] using (card_le_card sub).trans card_image_le

theorem used_insert {p : Finset (Wire n)} {w : Wire n} (h : w ∉ p) :
    used (insert w p) = used p + if w.isLeft then 1 else 0 := by
  unfold used
  rw [filter_insert]
  split
  · simp [card_insert_of_not_mem, h]
  · simp

namespace Machine
variable (M : Machine n S)

/-- Every reply to a fresh wire can be realized without changing the
state reached so far, even if the other copy has already been read. -/
theorem advance (z : Input n) (t : ℕ) (b : Bool)
    (fresh : M.wire t (M.run z t) ∉ M.past z t) :
    ∃ y, M.run y (t+1) = M.move t (M.run z t) b ∧
      M.past y (t+1) = insert (M.wire t (M.run z t)) (M.past z t) := by
  let y := Function.update z (M.wire t (M.run z t)) b
  have same := M.replay (t := t) (z := z) (y := y) (by
    intro w hw
    exact Function.update_of_ne (by rintro rfl; exact fresh hw) _ _)
  refine ⟨y,?_⟩
  rw [run,past,same.1,same.2]
  simp [y]

/-- Remaining time u corresponds to elapsed time len n - u. -/
def fixed (V : Table n) : Adaptive.Plan n S where
  ask u s := Sum.elim (fun p => some p.2) (fun _ => none) (M.wire (len n-u) s)
  go u s b := M.move (len n-u) s (Sum.elim (fun _ => b) V (M.wire (len n-u) s))

def Fresh : Prop := ∀ z t, t < len n → M.wire t (M.run z t) ∉ M.past z t

theorem remaining (V : Table n) (fresh : M.Fresh) (u t : ℕ) (z : Input n)
    (time : t+u = len n) :
    (M.fixed V).depth u (M.run z t) + used (M.past z t) ≤ 2*n := by
  induction u generalizing t z with
  | zero => rw [Adaptive.Plan.depth, zero_add]; exact used_le _
  | succ u ih =>
    have new := fresh z t (by omega)
    have clock : len n - (u+1) = t := by omega
    let s := M.run z t
    have step (b : Bool) :
        (M.fixed V).depth u (M.move t s b) +
          (used (M.past z t) + if (M.wire t s).isLeft then 1 else 0) ≤ 2*n := by
      obtain ⟨y,e,p⟩ := M.advance z t b new
      have h := ih (t+1) y (by omega)
      rw [e,p,used_insert new] at h
      exact h
    change (M.fixed V).depth (u+1) s + _ ≤ _
    rw [Adaptive.Plan.depth]
    cases h : M.wire t s with
    | inl j =>
      have l := step false
      have r := step true
      simp only [h,Sum.isLeft,if_true] at l r
      simp only [fixed,Adaptive.Plan.edge,clock,h,Sum.elim_inl,Option.isSome_some,if_true]
      unfold fixed at l r
      omega
    | inr a =>
      have q := step (V a)
      simp only [h,Sum.isLeft,Bool.false_eq_true,if_false] at q
      simp only [fixed,Adaptive.Plan.edge,clock,h,Sum.elim_inr,Option.isSome_none,
        Bool.false_eq_true,if_false,max_self]
      unfold fixed at q
      omega

theorem depth_bound (V : Table n) (fresh : M.Fresh) :
    (M.fixed V).depth (len n) M.initial ≤ 2*n := by
  simpa [used,past,run] using M.remaining V fresh (len n) 0 (diag (fun _ => false) V) (by simp)

theorem same_output (V : Table n) (a : Addr n) (u t : ℕ) (time : t+u = len n) :
    (M.fixed V).run M.answer a u (M.run (diag a V) t) =
      M.answer (M.run (diag a V) (len n)) := by
  induction u generalizing t with
  | zero => simp at time; simp [Adaptive.Plan.run,time]
  | succ u ih =>
    have h := ih (t+1) (by omega)
    have clock : len n - (u+1) = t := by omega
    rw [Adaptive.Plan.run]
    rw [run] at h
    cases e : M.wire t (M.run (diag a V) t) <;>
      simp only [fixed,Adaptive.Plan.edge,clock,e,Sum.elim_inl,Sum.elim_inr,Option.isSome_some,
        Option.isSome_none,Bool.false_eq_true,if_true,if_false] at h ⊢ <;> exact h

/-- Use all paths for the counting bound and just the diagonal for the
report. The report does not need to say which address copy was tested. -/
theorem report [Fintype S] (hn : 0 < n) (fresh : M.Fresh) (V : Table n) :
    ∃ m : Adaptive.Report n (Adaptive.slots (2*n) (Fintype.card S)),
    ∀ a, Adaptive.decode (2*n) m a = M.answer (M.run (diag a V) (len n)) := by
  classical
  obtain ⟨m,ok⟩ := (M.fixed V).compress M.answer hn (M.depth_bound V fresh)
  refine ⟨m,fun a => (ok a).trans ?_⟩
  exact M.same_output V a (len n) 0 (by simp)

#print axioms depth_bound
#print axioms report
end Machine
end FullRead
