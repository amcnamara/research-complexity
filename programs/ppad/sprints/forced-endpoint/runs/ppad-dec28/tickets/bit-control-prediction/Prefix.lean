import Std

/-! Prefix equations forced by mutuality. Index i represents gate i+1. -/
namespace ControlPrefix

abbrev Bits (s : Nat) := Fin s → Bool
variable {s : Nat} {G : Bits s → Bits s} {c x y r : Bits s} {j : Nat}

def mask (j : Nat) (x : Bits s) : Bits s :=
  fun i => if i.val < j then x i else false

def ordered (G : Bits s → Bits s) : Prop :=
  ∀ x y i, (∀ l : Fin s, l.val < i.val → x l = y l) → G x i = G y i

theorem mask_twice (x : Bits s) (i j : Nat) (le : i ≤ j) :
    mask i (mask j x) = mask i x := by
  funext l
  unfold mask
  by_cases a : l.val < i
  · simp [a, Nat.lt_of_lt_of_le a le]
  · simp [a]

theorem extend_trace (before : ordered G) (fixed : G c = c) (j : Nat) :
    mask (j+1) (G (mask j c)) = mask (j+1) c := by
  funext i
  by_cases h : i.val < j+1
  · have eq := before (mask j c) c i (by
      intro l lt
      have a : l.val < j := by omega
      simp [mask, a])
    simp only [mask, h, if_true] at eq ⊢
    rwa [fixed] at eq
  · simp [mask, h]

theorem determine (before : ordered G) (fixed : G c = c)
    (eq : x = mask j (G x)) : x = mask j c := by
  suffices h : ∀ t : Nat, ∀ i : Fin s, i.val < t → x i = mask j c i by
    exact funext fun i => h s i i.isLt
  intro t
  induction t with
  | zero => intro i hi; omega
  | succ t ih =>
    intro i hi
    have at_i := congrFun eq i
    by_cases b : i.val < j
    · have step := before x c i (by
        intro l lt
        rw [ih l (by omega)]
        have earlier : l.val < j := by omega
        simp [mask, earlier])
      simp only [mask, b, if_true] at at_i ⊢
      rw [at_i, step, fixed]
    · simpa [mask, b] using at_i

/-- A to B at equal masks, after using the copy equations. -/
theorem edgeAB (before : ordered G) (fixed : G c = c)
    (back : x = mask j r) (forward : r = G x) :
    x = mask j c ∧ r = G (mask j c) := by
  have m := determine before fixed (back.trans (congrArg (mask j) forward))
  exact ⟨m, by rw [forward, m]⟩

/-- B to C, with y denoting the new longer prefix. -/
theorem edgeBC (before : ordered G) (fixed : G c = c)
    (forward : y = mask (j+1) r) (back : x = mask j y) (gate : r = G x) :
    x = mask j c ∧ y = mask (j+1) c ∧ r = G (mask j c) := by
  rw [forward, mask_twice _ j (j+1) (by omega)] at back
  obtain ⟨m, n⟩ := edgeAB before fixed back gate
  exact ⟨m, by rw [forward, n, extend_trace before fixed], n⟩

/-- C to A, with y the shared longer prefix. -/
theorem edgeCA (before : ordered G) (fixed : G c = c)
    (forward : r = G y) (back : y = mask (j+1) r) (short : x = mask j y) :
    x = mask j c ∧ y = mask (j+1) c ∧ r = G (mask (j+1) c) := by
  obtain ⟨m, n⟩ := edgeAB before fixed back forward
  exact ⟨by rw [short, m, mask_twice _ j (j+1) (by omega)], m, n⟩

abbrev Guard := Bool × Bool × Bool

def phi (f : Bool) (u : Guard) : Guard := (f, u.1 && !u.2.2, u.2.1)

theorem permit : ∀ f g : Bool, ∀ u v : Guard,
    (phi f u = v ∧ phi g v = u) ↔
    (f = false ∧ g = false ∧ u = (false, false, false) ∧ v = (false, false, false)) := by
  intro f g ⟨x, y, z⟩ ⟨a, b, d⟩
  decide +revert

#print axioms extend_trace
#print axioms determine
#print axioms edgeAB
#print axioms edgeBC
#print axioms edgeCA
#print axioms permit
end ControlPrefix
