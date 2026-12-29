import Formula

/-! The descriptive formula need only agree where the earlier bits are
attained. A path budget suffices. Variables represent the positive switches. -/
namespace FormulaFront

variable {ι : Type} [DecidableEq ι]

def patch (s : List ι) (x y : ι → Bool) : ι → Bool :=
  fun i => if i ∈ s then x i else y i

def keep (s : List ι) (x y : ι → Bool) := ∀ i ∈ s, y i = x i

def Expr.freeze (s : List ι) (x : ι → Bool) : Expr ι → Expr ι
  | .var i => if i ∈ s then .fixed (x i) else .var i
  | .fixed b => .fixed b
  | .gate a l r => .gate a (l.freeze s x) (r.freeze s x)

theorem Expr.freeze_cost (f : Expr ι) (s : List ι) (x : ι → Bool) :
    (f.freeze s x).cost ≤ f.cost := by
  induction f with
  | var i => by_cases h : i ∈ s <;> simp [freeze, cost, h]
  | fixed b => exact Nat.le_refl _
  | gate _ _ _ l r => exact Nat.add_le_add l r

theorem Expr.freeze_read (f : Expr ι) (s : List ι) (x y : ι → Bool) :
    (f.freeze s x).read y = f.read (patch s x y) := by
  induction f with
  | var i => by_cases h : i ∈ s <;> simp [freeze, read, patch, h]
  | fixed b => rfl
  | gate _ _ _ l r => simp only [freeze, read, l, r]

/-- No disjointness between new and old lists is needed. -/
theorem restrict (f : Expr ι) (s : List ι) (x : ι → Bool) (t : Nat)
    (small : f.cost < (t+1)*(t+1)) :
    ∃ (z : ι → Bool) (u : List ι) (b : Bool),
      keep s x z ∧ u.length ≤ t ∧
      ∀ y, keep (s ++ u) z y → keep s x y ∧ f.read y = b := by
  obtain ⟨b, u, force, cost⟩ := cheap (f.freeze s x) t
    (Nat.lt_of_le_of_lt (f.freeze_cost _ _) small)
  let z := patch s x (fun _ => b)
  have kz : keep s x z := fun i hi => if_pos hi
  refine ⟨z, u, b, kz, cost, ?_⟩
  intro y ky
  have k : keep s x y :=
    fun i hi => (ky i (List.mem_append_left _ hi)).trans (kz i hi)
  refine ⟨k, ?_⟩
  let w := patch u (fun _ => b) y
  have eq : patch s x w = y := by
    funext i
    by_cases hs : i ∈ s
    · exact (if_pos hs).trans (k i hs).symm
    by_cases hu : i ∈ u
    · have h := ky i (List.mem_append_right _ hu)
      simpa [z, patch, w, hs, hu] using h.symm
    simp [patch, w, hs, hu]
  have h := force w (fun i hi => if_pos hi)
  rwa [Expr.freeze_read, eq] at h

abbrev Stream (ι : Type) (β : Type) := Nat → (ι → Bool) → β

def past (p : Stream ι Bool) (n : Nat) (x y : ι → Bool) :=
  ∀ i, i < n → p i y = p i x

def paid (t : Stream ι Nat) (x : ι → Bool) : Nat → Nat
  | 0 => 0
  | n+1 => paid t x n + t n x

theorem adaptive (p : Stream ι Bool) (t : Stream ι Nat) (j : Nat)
    (price : ∀ i, i < j → ∀ x y, past p i x y → t i y = t i x)
    (desc : ∀ i, i < j → ∀ x, ∃ f : Expr ι,
      f.cost < (t i x+1)*(t i x+1) ∧ ∀ y, past p i x y → f.read y = p i y) :
    ∃ (x : ι → Bool) (s : List ι), s.length ≤ paid t x j ∧
      ∀ y, keep s x y → past p j x y := by
  have bill (n : Nat) (hn : n ≤ j) (x y : ι → Bool)
      (agree : ∀ i, i < n → t i y = t i x) : paid t y n = paid t x n := by
    induction n with
    | zero => rfl
    | succ m ih =>
      rw [paid, paid, ih (by omega) (fun i h => agree i (by omega)), agree m (by omega)]
  suffices all : ∀ n, n ≤ j → ∃ (x : ι → Bool) (s : List ι),
      s.length ≤ paid t x n ∧ ∀ y, keep s x y → past p n x y from all j (Nat.le_refl _)
  intro n
  induction n with
  | zero =>
    exact fun _ => ⟨fun _ => false, [], Nat.le_refl _, fun _ _ i hi => by omega⟩
  | succ n ih =>
    intro hn
    obtain ⟨x, s, hs, hx⟩ := ih (by omega)
    obtain ⟨f, small, fit⟩ := desc n hn x
    obtain ⟨z, u, b, kz, hu, fix⟩ := restrict f s x (t n x) small
    have pre := hx z kz
    refine ⟨z, s ++ u, ?_, ?_⟩
    · have same : paid t z (n+1) = paid t x (n+1) := by
        apply bill _ hn
        intro i hi
        exact price i (by omega) x z (fun a ha => pre a (by omega))
      rw [List.length_append, same, paid]
      exact Nat.add_le_add hs hu
    intro y ky i hi
    obtain ⟨k, eq⟩ := fix y ky
    by_cases last : i = n
    · subst i
      have hz := (fix z (fun _ _ => rfl)).2
      rw [← fit y (hx y k), ← fit z pre, eq, hz]
    exact (hx y k i (by omega)).trans (pre i (by omega)).symm

#print axioms restrict
#print axioms adaptive
end FormulaFront
