import Std

/- Recover the nearer site using only the layer predicates and adjacency.
   Geometry supplies a bounded region, its two exits and one outward path. -/
namespace TwoExits

variable {α : Type} (E : α → α → Prop) (L : α → Nat)

def onward : Nat → α → Prop
  | 0, _ => True
  | k + 1, x => ∃ y, E x y ∧ L y = L x + 1 ∧ onward k y

def candidate (d k : Nat) (x : α) : Prop :=
  L x = d ∧ onward E L (k+1) x

def chosen (d k : Nat) (x : α) : Prop :=
  candidate E L d k x ∧
    ((∀ u, candidate E L d k u → u = x) ∨
     ∃ y, E x y ∧ L y = d+1 ∧ onward E L k y ∧
       ∃ z, candidate E L d k z ∧ ¬ E z y)

variable {E L} {p r : α} {d k : Nat} {U : α → Prop}

theorem frontier
    (lp : L p = d) (lr : L r = d+1)
    (ends : ∀ a b, U a → E a b → a ≠ p → a ≠ r → U b)
    {t : Nat} (limit : ∀ a, U a → L a < t)
    {x : α} (inside : U x) (walk : onward E L k x)
    (far : t ≤ L x + k) : L x ≤ d ∨ x = r := by
  induction k generalizing x with
  | zero =>
    have := limit x inside
    omega
  | succ k ih =>
    by_cases xp : x = p
    · left
      exact Nat.le_of_eq (xp ▸ lp : L x = d)
    by_cases xr : x = r
    · exact Or.inr xr
    obtain ⟨y, xy, ly, next⟩ := walk
    have step := ih (ends _ _ inside xy xp xr) next (by omega)
    left
    rcases step with h | eq
    · omega
    · rw [eq] at ly
      omega

theorem recover
    (lp : L p = d) (lr : L r = d+1) (link : E p r)
    (ends : ∀ a b, U a → E a b → a ≠ p → a ≠ r → U b)
    (level : ∀ a, L a = d → U a)
    (limit : ∀ a, U a → L a < d+1+k)
    {b : α} (out : ¬ U b) (pb : E p b)
    (lb : L b = d+1) (path : onward E L k b)
    (x : α) : chosen E L d k x ↔ x = p := by
  have cp : candidate E L d k p := ⟨lp, b, pb, by omega, path⟩
  constructor
  · rintro ⟨⟨lx, _⟩, only | ⟨y, xy, ly, tail, z, ⟨lz, more⟩, miss⟩⟩
    · exact (only p cp).symm
    by_cases xp : x = p
    · exact xp
    have xr : x ≠ r := by intro e; rw [e] at lx; omega
    have uy := ends x y (level _ lx) xy xp xr
    have yr : y = r := (frontier lp lr ends limit uy tail (by omega)).resolve_left (by omega)
    rw [yr] at miss
    by_cases zp : z = p
    · exact False.elim (miss (zp ▸ link))
    have zr : z ≠ r := by intro e; rw [e] at lz; omega
    -- A rival in the final layer needs an onward path too.
    have : False := by
      obtain ⟨w, zw, lw, walk⟩ := more
      have uw := ends z w (level _ lz) zw zp zr
      have wr : w = r :=
        (frontier lp lr ends limit uw walk (by omega)).resolve_left (by omega)
      exact miss (wr ▸ zw)
    exact False.elim this
  · rintro rfl
    refine ⟨cp, ?_⟩
    by_cases single : ∀ u, candidate E L d k u → u = x
    · exact Or.inl single
    obtain ⟨z, alt⟩ := Classical.not_forall.mp single
    have cz : candidate E L d k z := Classical.byContradiction (fun h => alt (fun a => False.elim (h a)))
    have zx : z ≠ x := fun e => alt (fun _ => e)
    have lz := cz.1
    have zr : z ≠ r := by intro e; rw [e] at lz; omega
    exact Or.inr ⟨b, pb, lb, path, z, cz, fun e => out (ends _ _ (level _ lz) e zx zr)⟩

end TwoExits
