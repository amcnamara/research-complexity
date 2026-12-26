import Std

namespace Clean

variable {Order Event X Tag Word : Type}

private theorem either (xs : List Order) (P Q : Order → Bool) :
    xs.countP (fun x => P x || Q x) ≤ xs.countP P + xs.countP Q := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.countP_cons]
    cases P x <;> cases Q x <;> simp <;> omega

private theorem unionCount (xs : List Order) (es : List Event)
    (hit : Event → Order → Bool) :
    xs.countP (fun x => es.any (fun e => hit e x)) ≤
    (es.map (fun e => xs.countP (hit e))).sum := by
  induction es with
  | nil => simp
  | cons e es ih =>
    simp only [List.map_cons, List.sum_cons, List.any_cons]
    exact Nat.le_trans (either xs (hit e) (fun x => es.any (fun a => hit a x)))
      (Nat.add_le_add_left ih _)

/- An event specifies a layer, relabelling and exceptional word.
   If a word is hit, its optional coordinates read back the prefix set.
   Events may have different prefix sizes. The counts are on orders, not
   pairs of orders and source words. -/
theorem common [DecidableEq Tag] (xs : List Order) (es : List Event)
    (danger : Order → Bool) (prefixSet : Event → Order → Tag)
    (read : Event → Word → Tag) (bad : Event → Word)
    (embed : Event → Order → X → Word) (allowed : Event → X → Prop)
    (recover : ∀ e ∈ es, ∀ o ∈ xs, danger o = false → ∀ x, allowed e x →
      read e (embed e o x) = prefixSet e o)
    (cap : Event → Nat)
    (cell : ∀ e ∈ es, xs.countP (fun o => decide (prefixSet e o = read e (bad e))) ≤ cap e)
    (room : xs.countP danger + (es.map cap).sum < xs.length) :
    ∃ o ∈ xs, danger o = false ∧ ∀ e ∈ es, ∀ x, allowed e x → embed e o x ≠ bad e := by
  let hit := fun e o => decide (prefixSet e o = read e (bad e))
  have sumCap (events : List Event) (sub : ∀ e ∈ events, e ∈ es) :
      (events.map (fun e => xs.countP (hit e))).sum ≤ (events.map cap).sum := by
    induction events with
    | nil => simp
    | cons e events ih =>
      simp only [List.map_cons, List.sum_cons]
      exact Nat.add_le_add (cell e (sub e (by simp)))
        (ih (fun a ha => sub a (List.mem_cons_of_mem e ha)))
  let blocked := fun o => danger o || es.any (fun e => hit e o)
  have small : xs.countP blocked < xs.length := by
    apply Nat.lt_of_le_of_lt (either xs danger (fun o => es.any (fun e => hit e o)))
    apply Nat.lt_of_le_of_lt _ room
    exact Nat.add_le_add_left (Nat.le_trans (unionCount xs es hit)
      (sumCap es (fun _ h => h))) _
  have good : ∃ o ∈ xs, blocked o = false := by
    apply Classical.byContradiction
    intro no
    have all : xs.countP blocked = xs.length := List.countP_eq_length.mpr (by
      intro o ho
      cases h : blocked o with
      | false => exact (no ⟨o, ho, h⟩).elim
      | true => rfl)
    omega
  obtain ⟨o, ho, clean⟩ := good
  have hs : danger o = false ∧ es.any (fun e => hit e o) = false := by
    simpa [blocked] using clean
  refine ⟨o, ho, hs.1, ?_⟩
  intro e he x hx collision
  have mark := recover e he o ho hs.1 x hx
  rw [collision] at mark
  have existsHit : es.any (fun e => hit e o) = true :=
    List.any_eq_true.mpr ⟨e, he, by simp [hit, mark]⟩
  exact Bool.noConfusion (hs.2.symm.trans existsHit)

-- On a safe placement the union of all cliques of the witness size
-- is exactly the core, also for negative source words.
theorem identify {Vertex Witness : Type} (core : Vertex → Prop)
    (present : Witness → Prop) (contains : Witness → Vertex → Prop)
    (inside : ∀ w x, present w → contains w x → core x)
    (cover : ∀ x, core x → ∃ w, present w ∧ contains w x) :
    (fun x => ∃ w, present w ∧ contains w x) = core := by
  funext x
  apply propext
  constructor
  · rintro ⟨w, hw, hx⟩
    exact inside w x hw hx
  · exact cover x

theorem gaps {C J i w w' : Nat} (lo : C+i ≤ w) (hi : w' ≤ C+J) (gap : w < w') :
    C+i+(w-C-i) = w ∧ w-C-i ≤ w'-C-(i+1) ∧ w'-C-(i+1) ≤ J := by omega

-- A clique using b outsiders needs b(k-b)+choose(b,2) optional edges.
theorem needed (k b : Nat) (pos : 1 ≤ b) (le : b ≤ k) :
    b * (k-1) ≤ 2 * (b * (k-b)) + b * (b-1) := by
  have eq : k-1 = (k-b) + (b-1) := by omega
  rw [eq, Nat.mul_add]
  omega

-- For the alternative grouping, omitting t+1 singletons is enough.
theorem group (k t b c : Nat) (outside : b ≤ t) (inside : c + (t+1) ≤ k) :
    b + c < k := by omega

-- Common denominator cleared. y and n are expected output numerators,
-- a is corrected incidence per edge. bad cases have been removed.
theorem separation (y n a first last wy wn gap slack : Nat)
    (yesNo : n + gap ≤ y)
    (lo : first ≤ wy) (hi : wn ≤ last)
    (span : a*(last-first) + slack ≤ gap) :
    n + a*wn + slack ≤ y + a*wy := by
  have u := Nat.mul_le_mul_left a lo
  have v := Nat.mul_le_mul_left a hi
  rw [Nat.mul_sub] at span
  omega

#print axioms common
#print axioms identify
#print axioms gaps
#print axioms needed
#print axioms group
#print axioms separation
end Clean
