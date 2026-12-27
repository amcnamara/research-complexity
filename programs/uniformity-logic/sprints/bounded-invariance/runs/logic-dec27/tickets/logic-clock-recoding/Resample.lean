import Std

/-!
A finite version of the one-row perturbation estimate. Fix all hidden
bits and all earlier arrays. Worlds enumerate the remaining finite
restrictions that the calculation inspects, with uniform multiplicity.
-/

namespace RowChange

variable {A B W R D : Type}

def total (as : List A) (f : A → Nat) : Nat :=
  (as.map f).sum

theorem constant (as : List A) (c : Nat) :
    total as (fun _ => c) = as.length * c := by
  simp [total, List.map_const', List.sum_replicate_nat]

theorem plus (as : List A) (f g : A → Nat) :
    total as (fun a => f a + g a) = total as f + total as g := by
  induction as with
  | nil => simp [total]
  | cons a as ih =>
    simp only [total, List.map_cons, List.sum_cons] at *
    omega

theorem mono (as : List A) {f g : A → Nat} (h : ∀ a, f a ≤ g a) :
    total as f ≤ total as g := by
  induction as with
  | nil => simp [total]
  | cons a as ih =>
    simp only [total, List.map_cons, List.sum_cons] at *
    exact Nat.add_le_add (h a) ih

theorem left_factor (as : List A) (c : Nat) (f : A → Nat) :
    total as (fun a => c * f a) = c * total as f := by
  induction as with
  | nil => simp [total]
  | cons a as ih =>
    simp only [total, List.map_cons, List.sum_cons, Nat.mul_add] at *
    rw [ih]

theorem commute (as : List A) (bs : List B) (f : A → B → Nat) :
    total as (fun a => total bs (f a)) =
    total bs (fun b => total as (fun a => f a b)) := by
  induction as with
  | nil =>
    change 0 = total bs (fun _ => 0)
    simp [constant]
  | cons a as ih =>
    change total bs (f a) + total as (fun x => total bs (f x)) =
      total bs (fun b => f a b + total as (fun x => f x b))
    rw [plus, ih]

theorem permute {as bs : List A} (p : as.Perm bs) (f : A → Nat) :
    total as f = total bs f := by
  induction p with
  | nil => rfl
  | cons _ _ ih =>
    simp only [total, List.map_cons, List.sum_cons] at *
    rw [ih]
  | swap => simp only [total, List.map_cons, List.sum_cons]; omega
  | trans _ _ ih₁ ih₂ => exact ih₁.trans ih₂

def mass (ws : List W) (rs : List R) (ds : List D) (f : W → R → D → Nat) :=
  total rs (fun r => total ds (fun d => total ws (fun w => f w r d)))

theorem mass_world (ws : List W) (rs : List R) (ds : List D)
    (f : W → R → D → Nat) :
    mass ws rs ds f =
    total ws (fun w => total rs (fun r => total ds (f w r))) := by
  unfold mass
  rw [← commute rs ws (fun r w => total ds (f w r))]
  congr 1
  funext r
  exact commute ds ws (fun d w => f w r d)

theorem mass_add (ws : List W) (rs : List R) (ds : List D)
    (f g : W → R → D → Nat) :
    mass ws rs ds (fun w r d => f w r d + g w r d) =
    mass ws rs ds f + mass ws rs ds g := by
  simp only [mass, plus]

theorem mass_mono (ws : List W) (rs : List R) (ds : List D)
    {f g : W → R → D → Nat} (h : ∀ w r d, f w r d ≤ g w r d) :
    mass ws rs ds f ≤ mass ws rs ds g := by
  exact mono rs fun r => mono ds fun d => mono ws fun w => h w r d

theorem preserve (ws : List W) (rs : List R) (ds : List D)
    (flip : R → D → W → W)
    (bij : ∀ r d, (ws.map (flip r d)).Perm ws)
    (f : W → R → D → Nat) :
    mass ws rs ds (fun w r d => f (flip r d w) r d) = mass ws rs ds f := by
  unfold mass
  congr 1
  funext r
  congr 1
  funext d
  have h := permute (bij r d) (fun w => f w r d)
  simpa only [total, List.map_map, Function.comp_def] using h

theorem mask_count [DecidableEq D] (ds : List D) (d : D) :
    total ds (fun a => if a = d then 1 else 0) = ds.count d := by
  induction ds with
  | nil => simp [total]
  | cons a ds ih =>
    simp only [total, List.map_cons, List.sum_cons, List.count_cons, beq_iff_eq] at *
    omega

/-- Each true old gate has exactly one successful mask when the
    right-hand side is frozen. Unknown dependence of that gate on
    future rows is allowed. -/
theorem perturb [DecidableEq D] (ws : List W) (rs : List R) (ds : List D)
    (flip : R → D → W → W)
    (old now : W → Bool) (need : W → D) (touch : W → R → Bool) (b : Nat)
    (bij : ∀ r d, (ws.map (flip r d)).Perm ws)
    (unique : ∀ w, ds.count (need w) = 1)
    (cost : ∀ w, total rs (fun r => (touch w r).toNat) ≤ b)
    (stable : ∀ w r d, touch w r = false → touch (flip r d w) r = false →
        now (flip r d w) = (old w && decide (d = need w))) :
    let fresh := rs.length * (ds.length * total ws (fun w => (now w).toNat))
    let fixed := rs.length * total ws (fun w => (old w).toNat)
    let err := ws.length * (ds.length * b)
    fresh ≤ fixed + 2*err ∧ fixed ≤ fresh + 2*err := by
  let actual := fun w r d => (now (flip r d w)).toNat
  let frozen := fun w (_ : R) d => (old w && decide (d = need w)).toNat
  let first := fun w r (_ : D) => (touch w r).toNat
  let last := fun w r d => (touch (flip r d w) r).toNat
  have ha : mass ws rs ds actual =
      rs.length * (ds.length * total ws (fun w => (now w).toNat)) := by
    have hh := preserve ws rs ds flip bij (fun w _ _ => (now w).toNat)
    exact hh.trans (by simp only [mass, constant])
  have hf : mass ws rs ds frozen =
      rs.length * total ws (fun w => (old w).toNat) := by
    have hcount (w : W) (r : R) : total ds (frozen w r) = (old w).toNat := by
      cases hh : old w
      · simp [frozen, hh, constant]
      · have funEq : frozen w r = fun d => if d = need w then 1 else 0 := by
          funext d
          by_cases hd : d = need w <;> simp [frozen, hh, hd]
        rw [funEq, mask_count, unique]
        rfl
    rw [mass_world]
    simp only [hcount, constant, left_factor]
  have hs : mass ws rs ds first ≤ ws.length * (ds.length * b) := by
    rw [mass_world, ← constant ws]
    apply mono
    intro w
    simp only [first, constant, left_factor]
    exact Nat.mul_le_mul_left _ (cost w)
  have he : mass ws rs ds last = mass ws rs ds first :=
    preserve ws rs ds flip bij first
  have hb (w : W) (r : R) (d : D) :
      actual w r d = frozen w r d ∨ 1 ≤ first w r d + last w r d := by
    cases h : touch w r <;> cases h' : touch (flip r d w) r
    · exact Or.inl (congrArg Bool.toNat (stable w r d h h'))
    all_goals right; simp [first, last, h, h']
  have ax (w : W) (r : R) (d : D) : actual w r d ≤ 1 := by
    simp only [actual]; cases now (flip r d w) <;> decide
  have fx (w : W) (r : R) (d : D) : frozen w r d ≤ 1 := by
    simp only [frozen]; cases old w <;> cases decide (d = need w) <;> decide
  have h₁ := mass_mono ws rs ds (f := actual)
    (g := fun w r d => frozen w r d + (first w r d + last w r d))
    (by intro w r d; dsimp only; have heq := hb w r d; have := ax w r d; omega)
  have h₂ := mass_mono ws rs ds (f := frozen)
    (g := fun w r d => actual w r d + (first w r d + last w r d))
    (by intro w r d; dsimp only; have heq := hb w r d; have := fx w r d; omega)
  simp only [mass_add] at h₁ h₂
  dsimp only
  omega

#print axioms preserve
#print axioms perturb
end RowChange
