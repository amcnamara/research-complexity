import Std

/-! The range argument permits some edited subcircuits. The type I
indexes intact inputs, E the exceptional inputs, A the possible changed
indices and D the possible live data words at each such index. -/

namespace SmallRange

variable {I E A D : Type}

def mask (u l w : Bool) (z : I → Bool) (side : Bool) (i : I) :=
  u || (l && (if side then w || z i else w && z i))

/-- If an unchanged index always forces the guard extremes, the vector
is uniform or decoded from one of the changed cases. -/
theorem code
    (u l w₀ w₁ side : Bool) (z : I → Bool) (decode : A → D → I → Bool)
    (active : u = false → l = true →
      (w₀ = false ∧ w₁ = true) ∨ ∃ a d, z = decode a d) :
    ∃ label : Bool ⊕ (A × D),
      mask u l (if side then w₁ else w₀) z side =
        Sum.elim (fun v : Bool => fun _ : I => v)
          (fun ad => decode ad.1 ad.2) label := by
  cases hu : u
  · cases hl : l
    · exact ⟨.inl false, by funext; simp [mask]⟩
    · rcases active hu hl with ⟨h₀,h₁⟩ | ⟨a,d,hd⟩
      · exact ⟨.inl side, by funext; cases side <;> simp [mask, h₀, h₁]⟩
      · cases side
        · cases w₀
          · exact ⟨.inl false, by funext; simp [mask]⟩
          · exact ⟨.inr (a,d), by funext; simp [mask, hd]⟩
        · cases w₁
          · exact ⟨.inr (a,d), by funext; simp [mask, hd]⟩
          · exact ⟨.inl true, by funext; simp [mask]⟩
  · exact ⟨.inl true, by funext; simp [mask]⟩

def cone (x y : I ⊕ E → Bool) := ∀ i, x i = true → y i = true

/-- One positive term per accepting code, including all exceptional bits.
The identity is needed only on represented words. -/
theorem dnf {L : Type} (decoder : L → I → Bool)
    (K : (I ⊕ E → Bool) → Prop)
    (increasing : ∀ v w, cone v w → K v → K w)
    (y : I ⊕ E → Bool) (label : L) (rep : ∀ i, y (.inl i) = decoder label i) :
    K y ↔ ∃ (l : L) (e : E → Bool),
      K (Sum.elim (decoder l) e) ∧ cone (Sum.elim (decoder l) e) y := by
  constructor
  · intro pass
    let e := fun i : E => y (.inr i)
    have h : Sum.elim (decoder label) e = y := by
      funext i
      cases i with
      | inl i => exact (rep i).symm
      | inr _ => rfl
    refine ⟨label, e, ?_⟩
    rw [h]
    exact ⟨pass, fun _ t => t⟩
  · rintro ⟨l,e,pass,le⟩
    exact increasing _ y le pass

#print axioms code
#print axioms dnf
end SmallRange
