import Std

/- The final projection bound after restricting the shifted pairs.
   Each nonempty all-positive rectangle contributes one right representative.
   The earlier restrictions and the size of the covered set are hand arguments. -/
namespace CubicCover

variable {X I : Type}

theorem unionBound (s : List X) (tests : List I) (p : X → I → Bool)
    (k b : Nat) (small : ∀ i ∈ tests, k * s.countP (fun x => p x i) ≤ b) :
    k * s.countP (fun x => tests.any (p x)) ≤ tests.length * b := by
  induction tests with
  | nil => simp
  | cons i tests ih =>
    have c := ih (fun j h => small j (by simp [h]))
    have d := small i (by simp)
    have splitCount :
        s.countP (fun x => (i :: tests).any (p x)) ≤
        s.countP (fun x => tests.any (p x)) + s.countP (fun x => p x i) := by
      clear d c small ih
      induction s with
      | nil => simp
      | cons a s ih =>
        simp only [List.countP_cons, List.any_cons] at ih ⊢
        cases h : p a i <;> cases h' : tests.any (p a) <;> simp [h, h'] <;> omega
    rw [List.length_cons, Nat.succ_mul]
    have e := Nat.mul_le_mul_left k splitCount
    rw [Nat.mul_add] at e
    omega

theorem projection (s reps : List X) (rows : List I) (hit : X → X → I → Bool)
    (k : Nat) (nonempty : 0 < s.length)
    (sparse : ∀ y ∈ s, ∀ i ∈ rows, k * s.countP (fun x => hit x y i) ≤ 2*s.length)
    (inside : ∀ y ∈ reps, y ∈ s)
    (many : s.length ≤ 2 * s.countP (fun x => s.any (fun y => rows.any (hit x y))))
    (cover : ∀ x ∈ s, (∃ y ∈ s, ∃ i ∈ rows, hit x y i = true) →
      ∃ z ∈ reps, ∃ j ∈ rows, hit x z j = true) :
    k ≤ 4 * reps.length * rows.length := by
  have mono : s.countP (fun x => s.any (fun y => rows.any (hit x y))) ≤
      s.countP (fun x => reps.any (fun y => rows.any (hit x y))) := by
    apply List.countP_mono_left
    intro x hx h
    simp only [List.any_eq_true] at h ⊢
    exact cover x hx h
  have u := unionBound s reps (fun x y => rows.any (hit x y)) k
    (rows.length * (2*s.length)) (fun y hy =>
       unionBound s rows (fun x => hit x y) k _ (sparse y (inside y hy)))
  have a := Nat.mul_le_mul_left k
    (Nat.le_trans many (Nat.mul_le_mul_left 2 mono))
  rw [← Nat.mul_assoc, Nat.mul_comm k 2, Nat.mul_assoc] at a
  have b := Nat.le_trans a (Nat.mul_le_mul_left 2 u)
  have eq : 2 * (reps.length * (rows.length * (2*s.length))) =
      4 * reps.length * rows.length * s.length := by
    rw [show 4 = 2*2 by decide]
    ac_rfl
  rw [eq] at b
  exact Nat.le_of_mul_le_mul_right b nonempty

#print axioms projection
end CubicCover
