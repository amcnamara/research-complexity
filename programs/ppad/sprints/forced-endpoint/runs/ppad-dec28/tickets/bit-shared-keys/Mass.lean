import Std

/- Finite signed double counting. F lists bottom choices, G lists the child
   choices conditional on f, and C lists actual certificates. -/
namespace SharedMass

variable {A B R : Type}

def sum (l : List A) (f : A → Int) : Int := (l.map f).sum

theorem move (l : List A) (f : A → Int) (k : Int) :
    sum l (fun x => f x * k) = sum l f * k := by
  induction l with
  | nil => simp [sum]
  | cons a l ih =>
    unfold sum at *
    simp only [List.map_cons, List.sum_cons, Int.add_mul, ih]

theorem exchange (l : List A) (m : List B) (w : A → B → Int) :
    sum l (fun a => sum m (w a)) = sum m (fun b => sum l (fun a => w a b)) := by
  induction l with
  | nil =>
    change 0 = sum m (fun _ => 0)
    induction m with
    | nil => rfl
    | cons x m ih =>
      change 0 = 0 + sum m (fun _ => 0)
      rw [Int.zero_add]; exact ih
  | cons a l ih =>
    have add (u v : B → Int) :
        sum m (fun b => u b + v b) = sum m u + sum m v := by
      clear ih
      induction m with
      | nil => simp [sum]
      | cons b m eq =>
        unfold sum at *
        simp only [List.map_cons, List.sum_cons, eq]
        omega
    change sum m (w a) + sum l (fun i => sum m (w i)) =
      sum m (fun b => w a b + sum l (fun i => w i b))
    rw [ih, add]

/-- Collapse one coordinate layer. A mask is 1 on matching choices and
    0 elsewhere. The equation also holds for arbitrary integer masks. -/
theorem layer (choices : List A) (records : List R)
    (weight : A → Int) (mask : A → R → Int) (value : R → Int) :
    sum choices (fun a => sum records (fun c => mask a c * value c) * weight a) =
      sum records (fun c => value c * sum choices (fun a => mask a c * weight a)) := by
  simp only [← move]
  rw [exchange]
  apply congrArg (sum records)
  funext c
  rw [Int.mul_comm (value c), ← move]
  apply congrArg (sum choices)
  funext a
  simp only [Int.mul_assoc, Int.mul_comm (value c)]

/-- Total mass over observed certificates, after summing unused child
    choices inside each bottom choice. Child weights and child masks
    may both vary with the complete bottom assignment. -/
theorem collapse (F : List A) (G : A → List B) (C : List R)
    (u : A → Int) (v : A → B → Int)
    (bottom : A → R → Int) (child : A → B → R → Int)
    (outerSign childSign bottomSign : R → Int)
    (unitF : sum F u = 1)
    (unitG : ∀ f, sum (G f) (v f) = 1)
    (inner : ∀ f c, bottom f c * sum (G f) (fun g => child f g c * v f g) =
      bottom f c * childSign c)
    (outer : ∀ c, sum F (fun f => bottom f c * u f) = bottomSign c)
    (fibres : ∀ f g, sum C (fun c => child f g c * (bottom f c * outerSign c)) = 1) :
    sum C (fun c => (outerSign c * childSign c) * bottomSign c) = 1 := by
  have mid (f : A) : sum C (fun c => bottom f c * (outerSign c * childSign c)) = 1 := by
    have eq := layer (G f) C (v f) (child f) (fun c => bottom f c * outerSign c)
    simp only [fibres, Int.one_mul, unitG] at eq
    rw [eq]
    apply congrArg (sum C)
    funext c
    rw [Int.mul_comm (bottom f c) (outerSign c), Int.mul_assoc, inner,
        ← Int.mul_assoc (bottom f c), Int.mul_comm (bottom f c) (outerSign c), Int.mul_assoc]
  have eq := layer F C u bottom (fun c => outerSign c * childSign c)
  simp only [mid, Int.one_mul, unitF, outer] at eq
  exact eq.symm

theorem odd (C : List R) (s : R → Int) (h : ∀ c ∈ C, s c = 1 ∨ s c = -1)
    (one : sum C s = 1) : C.length % 2 = 1 := by
  suffices (C.length : Int) % 2 = sum C s % 2 by omega
  clear one
  induction C with
  | nil => simp [sum]
  | cons a l ih =>
    have rest := ih (fun c hc => h c (List.mem_cons_of_mem a hc))
    change ((l.length : Int) + 1) % 2 = (s a + sum l s) % 2
    rcases h a (by simp) with e | e <;> omega

#print axioms collapse
#print axioms odd

end SharedMass
