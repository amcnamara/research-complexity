import Std

/-!
Charged subdivisions. A column on which every row passes one check
allows a separated replacement for this check on ALL passing pairs.
This statement does not assume a global passing column.
-/
namespace LiftProducts

variable {X Y : Type}

def ok (p q a b : Bool) : Prop := ((p && a) ^^ (q && b)) = true

/-- If the good column is 11, Alice always uses a singleton. -/
private theorem both (p q a b : Bool) (h : ok p q true true) (g : ok p q a b) :
    p = (p && a) ∧ (!p) = (q && b) := by
  cases p <;> cases q <;> cases a <;> cases b <;> simp [ok] at h g ⊢

/-- Otherwise the good column forces one of the two Alice bits. -/
private theorem first (p q a b : Bool) (h : ok p q true false) (g : ok p q a b) :
    a = (p && a) ∧ (!a) = (q && b) := by
  cases p <;> cases q <;> cases a <;> cases b <;> simp [ok] at h g ⊢

private theorem second (p q a b : Bool) (h : ok p q false true) (g : ok p q a b) :
    (!b) = (p && a) ∧ b = (q && b) := by
  cases p <;> cases q <;> cases a <;> cases b <;> simp [ok] at h g ⊢

theorem repair (p q : X → Bool) (a b : Y → Bool) (y₀ : Y)
    (h : ∀ x, ok (p x) (q x) (a y₀) (b y₀)) :
    ∃ (u : X → Bool) (v : Y → Bool), ∀ x y, ok (p x) (q x) (a y) (b y) →
      (u x ^^ v y) = (p x && a y) ∧ (!(u x ^^ v y)) = (q x && b y) := by
  cases ha : a y₀ <;> cases hb : b y₀
  · refine ⟨fun _ => false, fun _ => false, ?_⟩
    intro x y _
    have h' := h x
    simp [ok,ha,hb] at h'
  · refine ⟨fun _ => false, fun y => !(b y), ?_⟩
    intro x y g
    have h' := h x
    rw [ha,hb] at h'
    simpa using second _ _ _ _ h' g
  · refine ⟨fun _ => false, a, ?_⟩
    intro x y g
    have h' := h x
    rw [ha,hb] at h'
    simpa using first _ _ _ _ h' g
  · refine ⟨p, fun _ => false, ?_⟩
    intro x y g
    have h' := h x
    rw [ha,hb] at h'
    simpa using both _ _ _ _ h' g

/-- A list of source answers can be excluded by a single Bob input.
The decoder need only work on actual defects. -/
theorem fromList {O : Type} (R : X → Y → O → Prop) (L : O → Prop)
    (p q : X → Bool) (a b : Y → Bool)
    (decode : ∀ x y, ¬ ok (p x) (q x) (a y) (b y) → ∃ o, L o ∧ R x y o)
    (exclusion : ∃ y, ∀ x o, L o → ¬ R x y o) :
    ∃ (u : X → Bool) (v : Y → Bool), ∀ x y, ok (p x) (q x) (a y) (b y) →
      (u x ^^ v y) = (p x && a y) ∧ (!(u x ^^ v y)) = (q x && b y) := by
  obtain ⟨y,hy⟩ := exclusion
  apply repair p q a b y
  intro x
  apply Classical.byContradiction
  intro bad
  obtain ⟨o,ho,hr⟩ := decode x y bad
  exact hy x o ho hr

/-- At a core vertex, a wrong repaired parity is explained by a real
defect at this vertex or by a failing incident subdivision check. -/
theorem explain {I : Type} (star : List I) (u w : I → Bool) (good : I → Prop)
    (matchesWhenGood : ∀ i, good i → u i = w i) (charge : Bool)
    (bad : (star.map u).foldl Bool.xor false ≠ charge) :
    (star.map w).foldl Bool.xor false ≠ charge ∨ ∃ i ∈ star, ¬ good i := by
  apply Classical.byContradiction
  intro hn
  have hall (i : I) (hi : i ∈ star) : good i := by
    apply Classical.byContradiction
    exact fun h => hn (.inr ⟨i,hi,h⟩)
  have eq : star.map u = star.map w :=
    List.map_congr_left (fun i hi => matchesWhenGood i (hall i hi))
  rw [eq] at bad
  exact hn (.inl bad)

#print axioms repair
#print axioms fromList
#print axioms explain
end LiftProducts
