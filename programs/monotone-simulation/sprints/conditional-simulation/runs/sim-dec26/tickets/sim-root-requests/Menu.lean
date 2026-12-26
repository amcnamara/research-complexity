import Std

/- A deterministic count on a tree of actual requests.
   isMask w i means w covers the fresh coordinate i. -/
namespace RequestMenu

variable {I M S : Type} (isMask : M → I → Bool)

def hits (ws : List M) (i : I) : Nat :=
  (ws.filter (fun w => isMask w i)).length

def load (xs : List I) (w : M) : Nat :=
  (xs.filter (isMask w)).length

def frequent (b : Nat) (xs : List I) (ws : List M) : List I :=
  xs.filter (fun i => decide (ws.length ≤ b * hits isMask ws i))

theorem incidence (xs : List I) (ws : List M) :
    (xs.map (hits isMask ws)).sum = (ws.map (load isMask xs)).sum := by
  induction ws with
  | nil =>
    induction xs with
    | nil => simp
    | cons i xs ih => simp only [List.map_cons, List.sum_cons, ih]; simp [hits]
  | cons w ws ih =>
    rw [List.map_cons, List.sum_cons, ← ih]
    clear ih
    induction xs with
    | nil => simp [load]
    | cons x xs ih =>
      simp only [List.map_cons, List.sum_cons, ih]
      cases h : isMask w x <;>
        simp [hits, load, List.filter_cons, h] <;> omega

theorem upper (b a : Nat) (xs : List I) (ws : List M)
    (small : ∀ w ∈ ws, b * load isMask xs w ≤ a) :
    b * (ws.map (load isMask xs)).sum ≤ a * ws.length := by
  induction ws with
  | nil => simp
  | cons w ws ih =>
    have h := small w (.head _)
    have h' := ih (fun m hm => small m (.tail _ hm))
    simp only [List.map_cons, List.sum_cons, Nat.mul_add, List.length_cons, Nat.mul_one]
    omega

theorem lower (b : Nat) (xs : List I) (ws : List M) :
    (frequent isMask b xs ws).length * ws.length ≤
    b * (xs.map (hits isMask ws)).sum := by
  induction xs with
  | nil => simp [frequent]
  | cons x xs ih =>
    unfold frequent at *
    by_cases h : ws.length ≤ b * hits isMask ws x
    · simp only [List.filter_cons, decide_eq_true h, ↓reduceIte, List.length_cons,
        Nat.add_mul, Nat.one_mul, List.map_cons, List.sum_cons, Nat.mul_add]
      omega
    · simp only [List.filter_cons, decide_eq_false h, Bool.false_eq_true, ↓reduceIte,
        List.map_cons, List.sum_cons, Nat.mul_add]
      omega

theorem poolBound (b a : Nat) (xs : List I) (ws : List M)
    (pos : 0 < ws.length)
    (small : ∀ w ∈ ws, b * load isMask xs w ≤ a) :
    (frequent isMask b xs ws).length ≤ a := by
  have h := lower isMask b xs ws
  rw [incidence] at h
  exact Nat.le_of_mul_le_mul_right (Nat.le_trans h (upper isMask b a xs ws small)) pos

theorem rare (b : Nat) (xs : List I) (ws : List M) (i : I)
    (mem : i ∈ xs) (outside : i ∉ frequent isMask b xs ws) :
    b * hits isMask ws i < ws.length := by
  apply Nat.lt_of_not_ge
  intro h
  exact outside (List.mem_filter.mpr ⟨mem, decide_eq_true h⟩)

/-- Suppose all nodes of the selected proof still have a small candidate.
    Each internal node only needs ONE actual move outside its frequent pool.
    Its child retains at most the candidates hit by that move. -/
theorem count (b a : Nat) (xs : List I) (menu : S → List M)
    (node : Nat → S → Prop)
    (pos : ∀ n v, node n v → 0 < (menu v).length)
    (small : ∀ n v, node n v → ∀ w ∈ menu v, b * load isMask xs w ≤ a)
    (step : ∀ n v, node (n+1) v →
      (frequent isMask b xs (menu v)).length ≤ a →
      ∃ i y, i ∈ xs ∧ i ∉ frequent isMask b xs (menu v) ∧
        node n y ∧ (menu y).length ≤ hits isMask (menu v) i)
    (n : Nat) (v : S) (live : node n v) :
    b ^ n ≤ (menu v).length ∧ (0 < n → b ^ n < (menu v).length) := by
  induction n generalizing v with
  | zero =>
    exact ⟨by simpa using pos 0 v live, by omega⟩
  | succ n ih =>
    have h := poolBound isMask b a xs (menu v) (pos _ _ live) (small _ _ live)
    obtain ⟨i, y, mem, outside, child, le⟩ := step n v live h
    have r := rare isMask b xs (menu v) i mem outside
    have l := Nat.mul_le_mul_left b (Nat.le_trans (ih y child).1 le)
    have strict : b ^ (n+1) < (menu v).length := by
      rw [Nat.pow_succ, Nat.mul_comm]
      exact Nat.lt_of_le_of_lt l r
    exact ⟨Nat.le_of_lt strict, fun _ => strict⟩

#print axioms incidence
#print axioms upper
#print axioms lower
#print axioms poolBound
#print axioms rare
#print axioms count
end RequestMenu
