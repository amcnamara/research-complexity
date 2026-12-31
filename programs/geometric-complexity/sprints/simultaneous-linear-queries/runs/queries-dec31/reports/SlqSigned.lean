import SlqSupport

/- The actual input consists of arbitrary real prices on singles and
   unordered pairs. A topological ordering of physical nodes is a program
   with access to the entire input and all preceding wires. -/
namespace SlqSigned
open SlqGates SlqSupport SlqExposure SlqStep SlqQuery SlqNative Finset
noncomputable section

/-- Each wire appends one scalar. Only a binary comparison increments m.
    The linear maps have arbitrary real coefficients of either sign. -/
inductive Program : (E : Type) → [AddCommGroup E] → [Module ℝ E] → ℕ → (E → ℝ) → Prop where
  | last {E : Type} [AddCommGroup E] [Module ℝ E] (l : E →ₗ[ℝ] ℝ) (b : ℝ) :
      Program E 0 (fun x => l x + b)
  | wire {E : Type} [AddCommGroup E] [Module ℝ E] {m : ℕ} {f : E × ℝ → ℝ}
      (l : E →ₗ[ℝ] ℝ) (b : ℝ) (tail : Program (E × ℝ) m f) :
      Program E m (fun x => f (x, l x + b))
  | gate {E : Type} [AddCommGroup E] [Module ℝ E] {m : ℕ} {f : E × ℝ → ℝ}
      (l r : E →ₗ[ℝ] ℝ) (b c : ℝ) (tail : Program (E × ℝ) m f) :
      Program E (m+1) (fun x => f (x, max (l x + b) (r x + c)))

variable {E U W : Type} [AddCommGroup E] [Module ℝ E] [AddCommGroup U] [Module ℝ U]
  {m n u : ℕ} {f : E → ℝ}

theorem substitute (p : Graph E m f) (L : U →ₗ[ℝ] E) (b : E) :
    Graph U m (fun x => f (L x + b)) := by
  induction p generalizing U with
  | last l c =>
    simp only [map_add, add_assoc]
    exact .last (l.comp L) (l b+c)
  | gate l r c d _ ih =>
    simp only [map_add, add_assoc]
    have h := ih (L.prodMap (LinearMap.id : ℝ →ₗ[ℝ] ℝ)) (b,0)
    have he (x : U × ℝ) : L.prodMap (LinearMap.id : ℝ →ₗ[ℝ] ℝ) x + (b,0) =
        (L x.1 + b, x.2) := by ext <;> simp
    simp_rw [he] at h
    exact .gate (l.comp L) (r.comp L) (l b+c) (r b+d) h

theorem compress (p : Program E m f) : Graph E m f := by
  induction p with
  | last l b => exact .last l b
  | wire l b _ ih =>
    have h := substitute ih (LinearMap.id.prod l) (0,b)
    simpa [Prod.mk_add_mk] using h
  | gate l r b c _ ih => exact .gate l r b c ih

theorem implement (p : Hinges E m f) : Program E m f := by
  induction p with
  | last l => simpa using Program.last l 0
  | gate g _ ih => simpa using Program.gate g 0 0 0 ih

/-- Both implications hold at the identical physical count. -/
theorem sameCost {v : W → E} (m : ℕ) :
    (∃ f, Program (Price E) m f ∧ Uniform v f) ↔
      ∃ f, Program (Price E) m f ∧ Exact v f := by
  constructor
  · rintro ⟨f,p,h⟩
    obtain ⟨F,hF,ex⟩ := removeError (compress p) h
    exact ⟨F, implement hF,ex⟩
  · rintro ⟨f,p,h⟩
    exact ⟨f,p,h.uniform⟩

theorem support_le (v : W → E) (p : Price E) (c : ℝ) (le : ∀ x, p (v x) ≤ c) :
    ∀ y ∈ convexHull ℝ (Set.range v), p y ≤ c := by
  suffices h : convexHull ℝ (Set.range v) ⊆ {y | p y ≤ c} from fun _ hy => h hy
  apply convexHull_min
  · rintro _ ⟨x,rfl⟩
    exact le x
  intro x hx y hy a b ha hb hab
  change p x ≤ c at hx
  change p y ≤ c at hy
  change p _ ≤ c
  rw [map_add,map_smul,map_smul,smul_eq_mul,smul_eq_mul]
  exact (add_le_add (mul_le_mul_of_nonneg_left hx ha) (mul_le_mul_of_nonneg_left hy hb)).trans_eq
    (by rw [← add_mul,hab,one_mul])

/-- Support of the convex hull and maximum over the words coincide. -/
theorem hullSupport {h : Price (Display n) → ℝ} :
    Exact word h ↔ ∀ p, (∀ y ∈ corr n, p y ≤ h p) ∧ ∃ y ∈ corr n, h p = p y := by
  classical
  constructor
  · intro e p
    obtain ⟨le,x,hx⟩ := e p
    refine ⟨?_,word x,subset_convexHull ℝ _ ⟨x,rfl⟩,hx⟩
    exact support_le word p (h p) le
  · intro e p
    obtain ⟨le,y,hy,ey⟩ := e p
    have hn : (univ : Finset (Word (Fin n))).Nonempty := ⟨fun _ => false,mem_univ _⟩
    obtain ⟨w,_,best⟩ := exists_max_image univ (fun w => p (word w)) hn
    have upper := support_le word p (p (word w)) (fun x => best x (mem_univ _))
    have low (x) := le (word x) (subset_convexHull ℝ _ ⟨x,rfl⟩)
    exact ⟨low,w,le_antisymm (ey.trans_le (upper _ hy)) (low w)⟩

/-- The linear price extension to the redundant display does not change
    the count. The lower bound applies directly to the native program. -/
theorem uniform {F : Price (Display n) → ℝ} (prog : Program (Price (Display n)) m F)
    (h : Uniform word F) (size : u = n / 5) (hu : 128 ≤ u) :
    steps n u * T u ≤ m := by
  obtain ⟨f,hf,ex⟩ := removeError (compress prog) h
  have lifted : SlqSupport.Cost (Fin n) m := by
    have hx := ex.change (expand n)
    simp_rw [vertex] at hx
    exact ⟨_,hf.pre (back (expand n)),hx⟩
  simpa using SlqSupport.charge lifted (by simpa using size) hu

def bills (n : ℕ) : Set ℕ :=
  {m | ∃ f, Program (Price (Display n)) m f ∧ Exact word f}

def G (n : ℕ) := sInf (bills n)

#print axioms compress
#print axioms implement
#print axioms sameCost
#print axioms hullSupport
#print axioms uniform

/-- Starting with one candidate, fold over an arbitrary finite set.
    The construction supplies a feasible bill for each n. -/
theorem scan (S : Finset W) (a : Price E) (v : W → Price E) :
    ∃ f, Program E S.card f ∧ ∀ x, a x ≤ f x ∧ (∀ i ∈ S, v i x ≤ f x) ∧
      (f x = a x ∨ ∃ i ∈ S, f x = v i x) := by
  classical
  induction S using Finset.induction_on generalizing E with
  | empty =>
    refine ⟨a, ?_, fun x => by simp⟩
    simpa using Program.last a 0
  | @insert i S hi ih =>
    let fst := LinearMap.fst ℝ E ℝ
    let snd := LinearMap.snd ℝ E ℝ
    obtain ⟨f,p,h⟩ := ih snd (fun w => (v w).comp fst)
    rw [card_insert_of_not_mem hi]
    let y (x : E) := (x,max (a x) (v i x))
    refine ⟨fun x => f (y x), ?_, fun x => ?_⟩
    · simpa [y] using Program.gate a (v i) 0 0 p
    · obtain ⟨le,rest,eq⟩ := h (y x)
      change max (a x) (v i x) ≤ f (y x) at le
      refine ⟨(le_max_left _ _).trans le,fun j hj => ?_,?_⟩
      · rcases mem_insert.mp hj with rfl | hmem
        · exact (le_max_right _ _).trans le
        · exact rest j hmem
      · rcases eq with he | ⟨j,hj,he⟩
        · change f (y x) = max (a x) (v i x) at he
          rcases le_total (a x) (v i x) with ha | hb
          · exact Or.inr ⟨i,mem_insert_self _ _,he.trans (max_eq_right ha)⟩
          · exact Or.inl (he.trans (max_eq_left hb))
        · exact Or.inr ⟨j,mem_insert_of_mem hj,he⟩

theorem feasible (n : ℕ) : (bills n).Nonempty := by
  classical
  let z : Word (Fin n) := fun _ => false
  let v (w : Word (Fin n)) : Price (Price (Display n)) :=
    LinearMap.applyₗ (R := ℝ) (M₂ := ℝ) (word w)
  obtain ⟨f,p,h⟩ := scan univ (v z) v
  refine ⟨_,f,p,fun x => ⟨fun w => (h x).2.1 w (mem_univ _),?_⟩⟩
  rcases (h x).2.2 with hz | ⟨i,_,hi⟩
  · exact ⟨z,hz⟩
  · exact ⟨i,hi⟩

theorem attained (n : ℕ) : IsLeast (bills n) (G n) :=
  ⟨Nat.sInf_mem (feasible n), fun _ h => Nat.sInf_le h⟩

theorem transfer (size : u = n / 5) (hu : 128 ≤ u) : steps n u * T u ≤ G n := by
  obtain ⟨f,prog,h⟩ := (attained n).1
  exact uniform prog h.uniform size hu

#print axioms scan
#print axioms feasible
#print axioms attained
#print axioms transfer
end
end SlqSigned
