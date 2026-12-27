import Std

namespace FrozenRanges

-- There is at least one uncovered copy. For any successive copies,
-- every choice of meeting points has a late anchor point between them.
theorem avoid {h : Nat} (hit : Nat → Nat → Prop) (early : Nat → Prop)
    (slot : Nat → Nat) (bound : ∀ u, early u → slot u < h)
    (ordered : ∀ u v, early u → early v → u < v → slot u ≤ slot v)
    (convex : ∀ u v w, early u → early v → slot u = slot v →
        u < w → w < v → early w)
    (gap : ∀ i u v, i < h → hit i u → hit (i+1) v →
        ∃ w, u < w ∧ w < v ∧ ¬early w) :
    ∃ i, i ≤ h ∧ ∀ u, hit i u → ¬early u := by
  apply Classical.byContradiction
  intro no
  have meet : ∀ i, i ≤ h → ∃ u, hit i u ∧ early u := by
    intro i hi
    apply Classical.byContradiction
    exact fun f => no ⟨i, hi, fun u a b => f ⟨u, a, b⟩⟩
  have inc : ∀ i, i ≤ h → ∀ u, hit i u → early u → i ≤ slot u := by
    intro i
    induction i with
    | zero => exact fun _ _ _ _ => Nat.zero_le _
    | succ i ih =>
      intro le v hv ev
      obtain ⟨u, hu, eu⟩ := meet i (by omega)
      have small := ih (by omega) u hu eu
      obtain ⟨w, uw, wv, late⟩ := gap i u v (by omega) hu hv
      have ord := ordered u v eu ev (by omega)
      have ne : slot u ≠ slot v :=
        fun e => late (convex u v w eu ev e uw wv)
      omega
  obtain ⟨u, hu, eu⟩ := meet h (Nat.le_refl _)
  exact Nat.not_le.mpr (bound u eu) (inc h (Nat.le_refl _) u hu eu)

def turns : List Bool → Nat
  | [] => 0
  | [_] => 0
  | a :: b :: xs => (if a = b then 0 else 1) + turns (b :: xs)

theorem join (x y : List Bool) :
    turns (x ++ y) ≤ turns x + turns y + 1 := by
  induction x with
  | nil => simp [turns]
  | cons a x ih =>
    cases x with
    | nil =>
      cases y with
      | nil => simp [turns]
      | cons b y =>
        simp only [List.cons_append, List.nil_append, turns]
        split <;> omega
    | cons b x =>
      simp only [List.cons_append, turns] at *
      omega

-- One side of a threshold in a monotone generation sequence.
theorem threshold (a b : Nat) (p : Bool) :
    turns (List.replicate a p ++ List.replicate b (!p)) ≤ 1 := by
  have same : ∀ n q, turns (List.replicate n q) = 0 := by
    intro n q
    induction n with
    | zero => rfl
    | succ n ih =>
      cases n with
      | zero => rfl
      | succ n =>
        rw [List.replicate_succ] at ih
        rw [List.replicate_succ, List.replicate_succ, turns, if_pos rfl]
        omega
  have h := join (List.replicate a p) (List.replicate b (!p))
  simpa [same] using h

theorem localDemand (parts : List (List Bool))
    (inside : ∀ x ∈ parts, turns x ≤ 1) :
    turns parts.flatten + 1 ≤ 2*parts.length + (if parts = [] then 1 else 0) := by
  induction parts with
  | nil => decide
  | cons x parts ih =>
    have small := inside x (by simp)
    have rest := ih (fun a ha => inside a (List.mem_cons_of_mem x ha))
    have j := join x parts.flatten
    simp only [List.flatten_cons, List.length_cons, List.cons_ne_nil, if_false]
    cases parts with
    | nil => simpa using small
    | cons y ys =>
      simp only [List.cons_ne_nil, if_false] at rest
      omega

theorem disjointCharge (d : Nat) (z : List Nat)
    (cost : ∀ n ∈ z, d ≤ 2*n+1) :
    z.length * (d-1) ≤ 2 * z.sum := by
  induction z with
  | nil => simp
  | cons n ns ih =>
    have a := cost n (by simp)
    have b := ih (fun k hk => cost k (List.mem_cons_of_mem n hk))
    rw [List.length_cons, Nat.succ_mul, List.sum_cons]
    omega

#print axioms avoid
#print axioms threshold
#print axioms localDemand
#print axioms disjointCharge
end FrozenRanges
