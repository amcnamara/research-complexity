import Std

namespace FiniteViews

variable {X Color : Type}

def walk (g : X → X) : Nat → X → X
  | 0, x => x
  | n+1, x => g (walk g n x)

def point (h v : X → X) (x : X) (i j : Nat) : X := walk v j (walk h i x)

def clean (h v : X → X) (ok : X → Prop) (N : Nat) (x : X) :=
  ∀ i j, i < N → j < N → ok (point h v x i j)

-- Commutation is only needed at the prefixes of this walk from x.
theorem slide (f g : X → X) (x : X) (n : Nat)
    (eq : ∀ i, i < n → f (g (walk f i x)) = g (f (walk f i x))) :
    walk f n (g x) = g (walk f n x) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [walk, ih (fun i hi => eq i (by omega)), eq n (by omega)]
    rfl

theorem right (h v : X → X) (x : X) (i j : Nat) :
    point h v (h x) i j = point h v x (i+1) j := by
  unfold point
  rw [slide h h x i (by intros; rfl)]
  rfl

theorem above {h v : X → X} {ok : X → Prop} {N : Nat} {x : X}
    (hv : ∀ z, ok z → h (v z) = v (h z)) (good : clean h v ok N x)
    {i j : Nat} (hi : i < N) :
    point h v (v x) i j = point h v x i (j+1) := by
  unfold point
  rw [slide h v x i (fun a ha => hv _ (good a 0 (by omega) (by omega))),
      slide v v _ j (by intros; rfl)]
  rfl

theorem internal {h v : X → X} {ok : X → Prop} {N : Nat} {x : X}
    (hv : ∀ z, ok z → h (v z) = v (h z)) (good : clean h v ok N x)
    {i j : Nat} (hi : i < N) (hj : j < N) :
    point h v x (i+1) j = h (point h v x i j) :=
  slide v h (walk h i x) j (fun b hb => (hv _ (good i b hi (by omega))).symm)

-- A step on a different plane preserves this entire view. No global
-- commutation or relation on the points beyond its boundary is used.
theorem outside {h v g : X → X} {ok : X → Prop} {N : Nat} {x : X}
    {read : X → Color}
    (hg : ∀ z, ok z → h (g z) = g (h z))
    (vg : ∀ z, ok z → v (g z) = g (v z))
    (copied : ∀ z, ok z → read (g z) = read z)
    (good : clean h v ok N x) {i j : Nat} (hi : i < N) (hj : j < N) :
    read (point h v (g x) i j) = read (point h v x i j) := by
  unfold point
  rw [slide h g x i (fun a ha => hg _ (good a 0 (by omega) (by omega))),
      slide v g (walk h i x) j (fun b hb => vg _ (good i b hi (by omega)))]
  exact copied _ (good i j hi hj)

inductive Route (h v : X → X) (ok : X → Prop) (read : X → Color) (N : Nat) :
    X → X → Nat → Nat → Prop where
  | nil (x : X) : Route h v ok read N x x 0 0
  | east {x y a b} (tail : Route h v ok read N (h x) y a b) :
      Route h v ok read N x y (a+1) b
  | north {x y a b} (good : clean h v ok N x) (tail : Route h v ok read N (v x) y a b) :
      Route h v ok read N x y a (b+1)
  | other {x y a b} (g : X → X)
      (hg : ∀ z, ok z → h (g z) = g (h z))
      (vg : ∀ z, ok z → v (g z) = g (v z))
      (copied : ∀ z, ok z → read (g z) = read z)
      (good : clean h v ok N x) (tail : Route h v ok read N (g x) y a b) :
      Route h v ok read N x y a b

theorem transport {h v : X → X} {ok : X → Prop} {N : Nat} {x y : X}
    {read : X → Color} {a b i j : Nat}
    (hv : ∀ z, ok z → h (v z) = v (h z))
    (path : Route h v ok read N x y a b)
    (hi : i+a < N) (hj : j+b < N) :
    read (point h v y i j) = read (point h v x (i+a) (j+b)) := by
  induction path with
  | nil => rfl
  | east _ ih => rw [ih (by omega) hj, right, Nat.add_assoc]
  | north good _ ih => rw [ih hi (by omega), above hv good hi, Nat.add_assoc]
  | other _ hg vg copied good _ ih =>
    exact (ih hi hj).trans (outside hg vg copied good hi hj)

#print axioms slide
#print axioms right
#print axioms above
#print axioms internal
#print axioms outside
#print axioms transport
end FiniteViews
