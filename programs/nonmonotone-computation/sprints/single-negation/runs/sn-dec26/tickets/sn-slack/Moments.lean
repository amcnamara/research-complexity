import Std

/-!
An integer version of the reweighted three-moment test.
The hidden class is fixed when invoking transfer, so its sign may
be absorbed in the polynomial. Both lists have common mass units.
-/
namespace Moments

variable {I : Type}
abbrev Word (I : Type) := I → Int
abbrev Law (I : Type) := List (Int × Word I)

def total (a : Law I) (f : Word I → Int) : Int :=
  (a.map (fun v => v.1 * f v.2)).sum

theorem addTotal (a : Law I) (f g : Word I → Int) :
    total a (fun x => f x + g x) = total a f + total a g := by
  induction a with
  | nil => rfl
  | cons v a ih =>
    simp only [total, List.map_cons, List.sum_cons, Int.mul_add] at *
    omega

theorem scaleTotal (a : Law I) (c : Int) (f : Word I → Int) :
    total a (fun x => c * f x) = c * total a f := by
  induction a with
  | nil => simp [total]
  | cons v a ih =>
    simp only [total, List.map_cons, List.sum_cons] at *
    rw [ih, Int.mul_add, Int.mul_left_comm v.1 c]

-- Products can repeat coordinates. A monomial with a repeated coordinate
-- is still a function of at most its length in distinct coordinates.
inductive Deg (I : Type) : Nat → (Word I → Int) → Prop
  | const (n : Nat) (c : Int) : Deg I n (fun _ => c)
  | plus {n f g} : Deg I n f → Deg I n g → Deg I n (fun x => f x + g x)
  | times {n f} (i : I) : Deg I n f → Deg I (n+1) (fun x => x i * f x)
  | lift {n m f} : n ≤ m → Deg I n f → Deg I m f

variable {p q : Nat} {f g : Word I → Int}

theorem Deg.scale (c : Int) (h : Deg I p f) :
    Deg I p (fun x => c * f x) := by
  induction h with
  | const => exact .const _ _
  | plus _ _ h₁ h₂ =>
    simp only [Int.mul_add]
    exact .plus h₁ h₂
  | times i h ih =>
    simp only [Int.mul_left_comm c]
    exact .times i ih
  | lift le _ ih => exact .lift le ih

theorem Deg.product (h : Deg I p f) (j : Deg I q g) :
    Deg I (p + q) (fun x => f x * g x) := by
  induction h with
  | const n c => exact .lift (Nat.le_add_left _ _) (Deg.scale c j)
  | plus _ _ ih jh =>
    simp only [Int.add_mul]
    exact .plus ih jh
  | @times n f i h ih =>
    rw [show n + 1 + q = n + q + 1 by omega]
    simp only [Int.mul_assoc]
    exact .times i ih
  | lift le _ ih => exact .lift (Nat.add_le_add_right le _) ih

def mono : List I → Word I → Int
  | [], _ => 1
  | i :: is, x => x i * mono is x

def matchUpTo (a b : Law I) (n : Nat) :=
  ∀ l : List I, l.length ≤ n → total a (mono l) = total b (mono l)

theorem transferAux {a b : Law I} {n : Nat} (same : matchUpTo a b n) (h : Deg I p f)
    (l : List I) (hl : l.length + p ≤ n) :
    total a (fun x => mono l x * f x) = total b (fun x => mono l x * f x) := by
  induction h generalizing l with
  | const m c =>
    simp only [Int.mul_comm _ c]
    rw [scaleTotal, scaleTotal, same l (by omega)]
  | plus _ _ ih jh =>
    simp only [Int.mul_add]
    rw [addTotal, addTotal, ih l hl, jh l hl]
  | @times n f i _ ih =>
    have r := ih (i :: l) (by simp only [List.length_cons]; omega)
    simp only [mono, Int.mul_assoc] at r
    simp only [show ∀ x : Word I, x i * ((mono l x) * f x) = (mono l x) * (x i * f x) from fun _ => Int.mul_left_comm _ _ _] at r
    exact r
  | lift le _ ih => exact ih l (by omega)

theorem transfer {a b : Law I} {n : Nat} (same : matchUpTo a b n)
    (h : Deg I p f) (le : p ≤ n) : total a f = total b f := by
  have r := transferAux same h [] (by simpa)
  simpa [mono] using r

-- f is the signed predictor, g is the square root of the tilt.
theorem tilted {a b : Law I} {k : Nat} (same : matchUpTo a b (5*k))
    (hf : Deg I k f) (hg : Deg I k g) :
    let w := fun x => g x * g x
    total a (fun x => w x * f x) = total b (fun x => w x * f x) ∧
    total a (fun x => w x * (f x * f x)) = total b (fun x => w x * (f x * f x)) ∧
    total a (fun x => w x * (f x * (f x * f x))) =
      total b (fun x => w x * (f x * (f x * f x))) := by
  have hg2 := hg.product hg
  have hf2 := hf.product hf
  exact ⟨transfer same (hg2.product hf) (by omega),
    transfer same (hg2.product hf2) (by omega),
    transfer same (hg2.product (hf.product hf2)) (by omega)⟩

theorem square (z : Int) : 0 ≤ z*z := by
  by_cases h : 0 ≤ z
  · exact Int.mul_nonneg h h
  · have h' : 0 ≤ -z := by omega
    simpa only [Int.neg_mul_neg] using Int.mul_nonneg h' h'

theorem point (z d : Int) (hz : 0 ≤ z) :
    2*d * (z*z) ≤ d*d * z + z * (z*z) := by
  have h := Int.mul_nonneg hz (square (z-d))
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_comm d z, Int.mul_assoc] at h
  rw [show 2*d*(z*z) = z*(z*d) + z*(z*d) by
        rw [show (2:Int)*d = d+d by omega, Int.add_mul]
        ac_rfl]
  have h1 : z*(d*d) = d*d*z := by ac_rfl
  rw [h1] at h
  omega

-- If f has the right sign after absorbing the label on every atom of a,
-- the second moment on b cannot dominate the first and third together.
theorem obstruction {a b : Law I} {k : Nat} (same : matchUpTo a b (5*k))
    (hf : Deg I k f) (hg : Deg I k g) (d : Int)
    (correct : ∀ v ∈ a, 0 ≤ v.1 ∧ 0 ≤ f v.2) :
    let w := fun x => g x * g x
    2*d * total b (fun x => w x * (f x * f x)) ≤
      d*d * total b (fun x => w x * f x) +
        total b (fun x => w x * (f x * (f x * f x))) := by
  have ht := tilted same hf hg
  dsimp only at ht ⊢
  rw [← ht.1, ← ht.2.1, ← ht.2.2]
  clear ht same
  induction a with
  | nil => simp [total]
  | cons v a ih =>
    have head := correct v (List.mem_cons_self ..)
    have tail := ih (fun x hx => correct x (List.mem_cons_of_mem _ hx))
    have localBound := Int.mul_le_mul_of_nonneg_left (point (f v.2) d head.2)
      (Int.mul_nonneg head.1 (square (g v.2)))
    have one : 2*d * (v.1 * ((g v.2 * g v.2) * (f v.2 * f v.2))) ≤
        d*d * (v.1 * ((g v.2 * g v.2) * f v.2)) +
        v.1 * ((g v.2 * g v.2) * (f v.2 * (f v.2 * f v.2))) := by
      rw [Int.mul_add] at localBound
      simpa only [Int.mul_comm, Int.mul_left_comm, Int.mul_assoc] using localBound
    simp only [total, List.map_cons, List.sum_cons, Int.mul_add] at tail ⊢
    omega

#print axioms obstruction
#print axioms tilted
#print axioms point
end Moments
