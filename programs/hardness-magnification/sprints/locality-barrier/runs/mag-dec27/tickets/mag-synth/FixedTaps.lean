import Std

/-!
Restrict a trace to inputs supported on a single nonempty block.
A global wire can see which block is active. A local wire can read an
arbitrary nonempty disjunction of input bits in its own block.
-/
namespace FixedTaps

abbrev Word (t : Nat) := Fin t → Bool

inductive Tap (r t : Nat) where
  | global (f : Fin r → Bool)
  | disj (block : Fin r) (head : Fin t) (rest : List (Fin t))

variable {r t : Nat}

def Tap.read (i : Fin r) (x : Word t) : Tap r t → Bool
  | .global f => f i
  | .disj j u us => if j = i then x u || us.any x else false

def Tap.owner : Tap r t → Nat
  | .global _ => r
  | .disj j _ _ => j.val

def Tap.pin (u : Fin t) : Tap r t → Fin t
  | .global _ => u
  | .disj _ j _ => j

private theorem partition (p : Tap r t → Bool) (L : List (Tap r t)) :
    (L.filter p).length + (L.filter (fun a => !p a)).length = L.length := by
  induction L with
  | nil => simp
  | cons a l ih =>
    cases e : p a <;> simp [List.filter, e] <;> omega

private theorem count (k c : Nat) (L : List (Tap r t))
    (h : ∀ i < k, c ≤ (L.filter (fun a => a.owner == i)).length) :
    c * k ≤ L.length := by
  induction k generalizing L with
  | zero => simp
  | succ k ih =>
    let p := fun a : Tap r t => a.owner == k
    have prev : c * k ≤ (L.filter (fun a => !(p a))).length := by
      apply ih
      intro i hi
      rw [List.filter_filter]
      apply Nat.le_trans (h i (Nat.lt_succ_of_lt hi))
      have e : (L.filter fun a => a.owner == i && !(p a)) =
          L.filter (fun a => a.owner == i) := by
        apply List.filter_congr
        intro a _
        by_cases eq : a.owner = i
        · simp [eq, p, Nat.ne_of_lt hi]
        · simp [eq]
      rw [e]
      exact Nat.le_refl _
    have cur : c ≤ (L.filter p).length := h k (Nat.lt_succ_self _)
    have := partition p L
    rw [Nat.mul_succ]
    omega

private theorem light (hr : 0 < r) (L : List (Tap r t)) :
    ∃ i : Fin r, (L.filter fun a => a.owner == i.val).length ≤ L.length / r := by
  apply Classical.byContradiction
  intro no
  have bound : (L.length / r + 1) * r ≤ L.length := by
    apply count
    intro i hi
    exact Nat.lt_of_not_ge (fun h => no ⟨⟨i, hi⟩, h⟩)
  exact Nat.not_succ_le_self _ ((Nat.le_div_iff_mul_le hr).mpr bound)

/-- One block and at most floor(D/r)+1 pinned bits make all D tapped values
constant on the remaining subcube. Pins can repeat. The first one guarantees
that the word is nonempty, as required by the trace restriction. -/
theorem hiddenCube (hr : 0 < r) (ht : 0 < t) (L : List (Tap r t)) :
    ∃ (i : Fin r) (pins : List (Fin t)),
      0 < pins.length ∧ pins.length ≤ L.length / r + 1 ∧
      ∀ x y : Word t, (∀ j ∈ pins, x j = true) → (∀ j ∈ pins, y j = true) →
        L.map (Tap.read i x) = L.map (Tap.read i y) := by
  let u : Fin t := ⟨0, ht⟩
  obtain ⟨i, hi⟩ := light hr L
  let U := L.filter fun a => a.owner == i.val
  refine ⟨i, u :: U.map (Tap.pin u), by simp, ?_, ?_⟩
  · simpa [U] using hi
  intro x y hx hy
  apply List.map_congr_left
  intro a ha
  cases a with
  | global => rfl
  | disj j b bs =>
    by_cases e : j = i
    · subst j
      have hU : Tap.disj i b bs ∈ U := List.mem_filter.mpr ⟨ha, by simp [Tap.owner]⟩
      have pin : b ∈ u :: U.map (Tap.pin u) :=
        List.mem_cons.mpr (Or.inr (List.mem_map_of_mem (f := Tap.pin u) hU))
      simp [Tap.read, hx b pin, hy b pin]
    · simp [Tap.read, e]

#print axioms hiddenCube
end FixedTaps
